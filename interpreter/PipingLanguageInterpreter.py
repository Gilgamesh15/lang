from typing import Any

from lang.PipingLanguageVisitor import PipingLanguageVisitor


class Value:
    def __init__(self, value:Any, type_name:str):
        self.value = value
        self.type_name = type_name
    
    def __str__(self):
        return f"<{self.type_name}, {self.value}>"
    
    def __repr__(self):
        return self.__str__()

class NumberValue(Value):
    def __init__(self, value:float):
        super().__init__(value, "Number")


class StringValue(Value):
    def __init__(self, value:str):
        super().__init__(value[1:-1] if value.startswith('"') and value.endswith('"') else value, "String")


class BooleanValue(Value):
    """
    Represents boolean values (true or false).
    
    We need to convert from the string tokens "true" and "false" that
    appear in the source code to actual Python boolean values that we
    can work with in the interpreter.
    """
    def __init__(self, value):
        if isinstance(value, bool):
            bool_val = value
        elif isinstance(value, str):
            bool_val = (value == "true")
        else:
            bool_val = bool(value)
        super().__init__(bool_val, "Boolean")

class NullValue(Value):
    """
    Represents a null/none value.

    Used as the return value for functions that don't return anything
    meaningful, like Print.
    """
    def __init__(self):
        super().__init__(None, "Null")

    def is_truthy(self):
        return False

class NativeFunction:
    """
    Represents a built-in function implemented in Python.

    This allows us to have standard library functions that are callable
    just like user-defined functions, but are implemented in Python rather
    than in PipingLanguage source code.
    """
    def __init__(self, name, callable_fn, param_count=-1):
        self.name = name
        self.callable = callable_fn
        self.param_count = param_count  # -1 means variadic

class ReturnException(Exception):
    """
    Exception used to implement return statement semantics.
    
    When a return statement executes, we throw this exception carrying
    the return value. The function call handler catches it and extracts
    the value to return to the caller. This is a common pattern in
    tree-walking interpreters because it cleanly handles early returns
    from any depth of nesting.
    """
    def __init__(self, value):
        self.value = value
        super().__init__()

class PipingLanguageInterpreter(PipingLanguageVisitor):
    def __init__(self):
        self.scopes = [{}]
        self.functions = {}
        self._load_stdlib()

    def _load_stdlib(self):
        self.functions['Print'] = NativeFunction(
            'Print',
            self._builtin_print,
            param_count=-1  # variadic - accepts any number of arguments
        )

    def _builtin_print(self, args):
        """
        Built-in print function.

        Prints all arguments separated by spaces, followed by a newline.
        Returns NullValue.
        """
        output = ' '.join(
            str(arg.value) if hasattr(arg, 'value') else str(arg)
            for arg in args
        )
        print(output)
        return NullValue()

    def push_scope(self):
        self.scopes.append({})
    
    def pop_scope(self):
        if len(self.scopes) <= 1:
            raise RuntimeError("Cannot pop the global scope")
        self.scopes.pop()
    
    def lookup_variable(self, name):
        for scope in reversed(self.scopes):
            if name in scope:
                return scope[name]
        raise RuntimeError(f"Undefined variable: {name}")
    
    def set_variable(self, name, value):
        self.scopes[-1][name] = value
    
    def assign_variable(self, name, value):
        for scope in reversed(self.scopes):
            if name in scope:
                scope[name] = value
                return
        
        raise RuntimeError(f"Undefined variable: {name}")
    
    def execute(self, program_ctx):
        self.visit(program_ctx)
    
    def visitProgram(self, ctx):
        statements = ctx.statement()
        
        for statement_ctx in statements:
            self.visit(statement_ctx)
        
        return None
    
    def visitStatement(self, ctx):
        if ctx.getChild(0).getText() == 'var':
            if ctx.tuplePattern():
                return self.visitTupleDeclaration(ctx)
            else:
                var_name = ctx.ID().getText()
                self.set_variable(var_name, self.visit(ctx.expression()))
                return None
        
        elif ctx.ID() and ctx.getChild(1).getText() == '=':
            var_name = ctx.ID().getText()
            value = self.visit(ctx.expression())
            for scope in reversed(self.scopes):
                if var_name in scope:
                    scope[var_name] = value
                    break
            else:
                raise RuntimeError(f"Undefined variable: {var_name}")

            return None
        
        elif ctx.ifStatement():
            return self.visit(ctx.ifStatement())
        
        elif ctx.whileStatement():
            return self.visit(ctx.whileStatement())
        
        elif ctx.forStatement():
            return self.visit(ctx.forStatement())
        
        elif ctx.functionDef():
            return self.visit(ctx.functionDef())
        
        elif ctx.returnStatement():
            return self.visit(ctx.returnStatement())
        
        elif ctx.functionCall():
            self.visit(ctx.functionCall())
            return None
        
        elif ctx.block():
            return self.visit(ctx.block())
        
        else:
            raise RuntimeError(f"Unknown statement type: {ctx.getText()}")
    
    def visitTupleDeclaration(self, ctx):
        pattern = ctx.tuplePattern()
        var_names = [id_node.getText() for id_node in pattern.ID()]
        
        value = self.visit(ctx.expression())
        
        if not isinstance(value, tuple):
            raise RuntimeError(
                f"Cannot destructure non-tuple value: expected {len(var_names)} values "
                f"but got {value}"
            )
        
        if len(value) != len(var_names):
            raise RuntimeError(
                f"Cannot destructure tuple: expected {len(var_names)} values "
                f"but got {len(value)}"
            )
        
        for var_name, element_value in zip(var_names, value):
            self.set_variable(var_name, element_value)
        
        return None
    
    def visitBlock(self, ctx):
        self.push_scope()
        
        try:
            statements = ctx.statement()
            for statement_ctx in statements:
                self.visit(statement_ctx)
        finally:
            self.pop_scope()
        
        return None
    
    def visitIfStatement(self, ctx):
        main_condition = self.visit(ctx.expression())

        if main_condition.value is True:
            self.visit(ctx.block())
        else:
            executed = False

            for else_if_ctx in ctx.elseIfStatement():
                cond = self.visit(else_if_ctx.expression())
                if cond.value is True:
                    self.visit(else_if_ctx.block())
                    executed = True
                    break

            if not executed and ctx.elseStatement():
                self.visit(ctx.elseStatement().block())

        return None

    def visitWhileStatement(self, ctx):
        while True:
            condition = self.visit(ctx.expression())
            if not condition.value is True:
                break
            self.visit(ctx.block())
        
        return None
    
    def visitForStatement(self, ctx):
        if ctx.forInit().getChildCount() > 0:
            self.visit(ctx.forInit())
        
        while True:
            if ctx.expression():
                condition = self.visit(ctx.expression())
                if condition.value is False:
                    break
            
            self.visit(ctx.block())
            
            if ctx.forUpdate().getChildCount() > 0:
                self.visit(ctx.forUpdate())
        
        return None
    
    def visitForInit(self, ctx):
        if ctx.getChildCount() == 0:
            return None
        
        var_name = ctx.ID().getText()
        value = self.visit(ctx.expression())
        self.scopes[-1][var_name] = value
        
        return None
    
    def visitForUpdate(self, ctx):
        if ctx.getChildCount() == 0:
            return None
        
        var_name = ctx.ID().getText()
        value = self.visit(ctx.expression())
        self.scopes[-1][var_name] = value
        
        return None
    
    def visitFunctionDef(self, ctx):
        func_name = ctx.FUNC_ID().getText()
        self.functions[func_name] = ctx
        return None
    
    def visitFunctionCall(self, ctx):
        func_name = ctx.FUNC_ID().getText()

        if func_name not in self.functions:
            raise RuntimeError(f"Undefined function: {func_name}")

        func_def = self.functions[func_name]

        arguments = []
        if ctx.argumentList():
            for arg_expr in ctx.argumentList().expression():
                arguments.append(self.visit(arg_expr))

        # Check if it's a native (built-in) function
        if isinstance(func_def, NativeFunction):
            # Validate argument count for non-variadic functions
            if func_def.param_count != -1 and len(arguments) != func_def.param_count:
                raise RuntimeError(
                    f"Function {func_name} expects {func_def.param_count} arguments "
                    f"but got {len(arguments)}"
                )
            return func_def.callable(arguments)

        # User-defined function handling
        func_def_ctx = func_def

        # Get parameter names
        param_names = []
        if func_def_ctx.parameterList():
            for param_id in func_def_ctx.parameterList().ID():
                param_names.append(param_id.getText())
        
        # Check argument count matches parameter count
        if len(arguments) != len(param_names):
            raise RuntimeError(
                f"Function {func_name} expects {len(param_names)} arguments "
                f"but got {len(arguments)}"
            )
        
        # Create new scope for function execution
        self.push_scope()
        
        try:
            # Bind parameters to arguments
            for param_name, arg_value in zip(param_names, arguments):
                self.set_variable(param_name, arg_value)
            
            # Execute function body
            try:
                self.visit(func_def_ctx.block())
                # If no return statement was executed, return a default value
                return NumberValue(0)
            except ReturnException as ret:
                # A return statement was executed, extract its value
                return ret.value
        finally:
            # Always clean up the function scope
            self.pop_scope()
    
    def visitReturnStatement(self, ctx):
        if ctx.tupleLiteral():
            return_value = self.visit(ctx.tupleLiteral())
        else:
            return_value = self.visit(ctx.expression())
        
        raise ReturnException(return_value)
    
    def visitTupleLiteral(self, ctx):
        values = ()
        for expr_ctx in ctx.expression():
            values += (self.visit(expr_ctx),)
        return values
    
    def visitExpression(self, ctx):
        return self.visit(ctx.pipeExpression())
    
    def visitPipeExpression(self, ctx):
        if ctx.getChildCount() == 1:
            return self.visit(ctx.logicalOrExpression())
    
        left_value = self.visit(ctx.pipeExpression())
        func_call_ctx = ctx.functionCall()
        func_name = func_call_ctx.FUNC_ID().getText()
    
        if func_name not in self.functions:
            raise RuntimeError(f"Undefined function: {func_name}")

        func_def = self.functions[func_name]

        piped_args = (left_value,)

        explicit_args = ()
        if func_call_ctx.argumentList():
            for arg_expr in func_call_ctx.argumentList().expression():
                explicit_args += (self.visit(arg_expr),)

        all_arguments = piped_args + explicit_args

        if isinstance(func_def, NativeFunction):
            # Validate argument count for non-variadic functions
            if func_def.param_count != -1 and len(all_arguments) != func_def.param_count:
                raise RuntimeError(
                    f"Function {func_name} expects {func_def.param_count} arguments "
                    f"but got {len(all_arguments)} (from pipe and explicit args)"
                )
            return func_def.callable(all_arguments)

        # User-defined function handling
        func_def_ctx = func_def

        param_names = []
        if func_def_ctx.parameterList():
            for param_id in func_def_ctx.parameterList().ID():
                param_names.append(param_id.getText())

        # Check argument count
        if len(all_arguments) != len(param_names):
            raise RuntimeError(
                f"Function {func_name} expects {len(param_names)} arguments "
                f"but got {len(all_arguments)} (from pipe and explicit args)"
            )

        # Execute the function with combined arguments
        self.push_scope()
        
        try:
            # Bind parameters to combined arguments
            for param_name, arg_value in zip(param_names, all_arguments):
                self.set_variable(param_name, arg_value)
            
            # Execute function body
            try:
                self.visit(func_def_ctx.block())
                return NumberValue(0)
            except ReturnException as ret:
                return ret.value
        finally:
            self.pop_scope()
    
    def visitLogicalOrExpression(self, ctx):
        if ctx.getChildCount() == 1:
            return self.visit(ctx.logicalAndExpression())
        
        left = self.visit(ctx.logicalOrExpression())
        right = self.visit(ctx.logicalAndExpression())
        
        if not isinstance(left, BooleanValue) or not isinstance(right, BooleanValue):
            raise RuntimeError(
                f"Logical OR requires boolean operands, got {left.type_name} and {right.type_name}"
            )
            
        if left.value is True:
            return BooleanValue(True)
        
        return BooleanValue(right.value is True)
    
    def visitLogicalAndExpression(self, ctx):
        if ctx.getChildCount() == 1:
            return self.visit(ctx.equalityExpression())
        
        left = self.visit(ctx.logicalAndExpression())
        right = self.visit(ctx.equalityExpression())
        
        if not isinstance(left, BooleanValue) or not isinstance(right, BooleanValue):
            raise RuntimeError(
                f"Logical AND requires boolean operands, got {left.type_name} and {right.type_name}"
            )
            
        if left.value is False:
            return BooleanValue(False)
        
        return BooleanValue(right.value is True)
    
    def visitEqualityExpression(self, ctx):
        if ctx.getChildCount() == 1:
            return self.visit(ctx.relationalExpression())
        
        left = self.visit(ctx.equalityExpression())
        right = self.visit(ctx.relationalExpression())
        operator = ctx.getChild(1).getText()
        
        if operator == '==':
            if isinstance(left, NumberValue) and isinstance(right, NumberValue):
                return BooleanValue(left.value == right.value)
            elif isinstance(left, BooleanValue) and isinstance(right, BooleanValue):
                return BooleanValue(left.value == right.value)
            else:
                raise RuntimeError(
                    f"Equality operator '==' requires operands of same type and both must be Number or Boolean, "
                    f"got {left.type_name} and {right.type_name}"
                )
        elif operator == '!=':
            if isinstance(left, NumberValue) and isinstance(right, NumberValue):
                return BooleanValue(left.value != right.value)
            elif isinstance(left, BooleanValue) and isinstance(right, BooleanValue):
                return BooleanValue(left.value != right.value)
            else:
                raise RuntimeError(
                    f"Inequality operator '!=' requires operands of same type and both must be Number or Boolean, "
                    f"got {left.type_name} and {right.type_name}"
                )
        else:
            raise RuntimeError(f"Unknown equality operator: {operator}")
    
    def visitRelationalExpression(self, ctx):
        if ctx.getChildCount() == 1:
            return self.visit(ctx.additiveExpression())
        
        left = self.visit(ctx.relationalExpression())
        right = self.visit(ctx.additiveExpression())
        operator = ctx.getChild(1).getText()
        
        if not isinstance(left, NumberValue) or not isinstance(right, NumberValue):
            raise RuntimeError(
                f"Relational operator {operator} requires numeric operands, "
                f"got {left.type_name} and {right.type_name}"
            )
        
        left_val = left.value
        right_val = right.value
        
        if operator == '<':
            return BooleanValue(left_val < right_val)
        elif operator == '>':
            return BooleanValue(left_val > right_val)
        elif operator == '<=':
            return BooleanValue(left_val <= right_val)
        elif operator == '>=':
            return BooleanValue(left_val >= right_val)
        else:
            raise RuntimeError(f"Unknown relational operator: {operator}")
    
    def visitAdditiveExpression(self, ctx):
        if ctx.getChildCount() == 1:
            return self.visit(ctx.multiplicativeExpression())
        
        left = self.visit(ctx.additiveExpression())
        right = self.visit(ctx.multiplicativeExpression())
        operator = ctx.getChild(1).getText()
        
        if operator == '+':
            if not isinstance(left, NumberValue) or not isinstance(right, NumberValue):
                raise RuntimeError(
                    f"Addition requires numeric operands, "
                    f"got {left.type_name} and {right.type_name}"
                )
            return NumberValue(left.value + right.value)
        elif operator == '-':
            if not isinstance(left, NumberValue) or not isinstance(right, NumberValue):
                raise RuntimeError(
                    f"Subtraction requires numeric operands, "
                    f"got {left.type_name} and {right.type_name}"
                )
            return NumberValue(left.value - right.value)
        else:
            raise RuntimeError(f"Unknown additive operator: {operator}")
    
    def visitMultiplicativeExpression(self, ctx):
        if ctx.getChildCount() == 1:
            return self.visit(ctx.unaryExpression())
        
        left = self.visit(ctx.multiplicativeExpression())
        right = self.visit(ctx.unaryExpression())
        operator = ctx.getChild(1).getText()
        
        if not isinstance(left, NumberValue) or not isinstance(right, NumberValue):
            raise RuntimeError(
                f"Arithmetic operator {operator} requires numeric operands, "
                f"got {left.type_name} and {right.type_name}"
            )
        
        left_val = left.value
        right_val = right.value
        
        if operator == '*':
            return NumberValue(left_val * right_val)
        elif operator == '/':
            if right_val == 0:
                raise RuntimeError("Division by zero")
            return NumberValue(left_val / right_val)
        else:
            raise RuntimeError(f"Unknown multiplicative operator: {operator}")
    
    def visitUnaryExpression(self, ctx):
        if ctx.getChildCount() == 1:
            return self.visit(ctx.primaryExpression())
        
        operator = ctx.getChild(0).getText()
        operand = self.visit(ctx.unaryExpression())
        
        if operator == '-':
            if not isinstance(operand, NumberValue):
                raise RuntimeError(
                    f"Unary minus requires a numeric operand, got {operand.type_name}"
                )
            return NumberValue(-operand.value)
        elif operator == '!':
            if not isinstance(operand, BooleanValue):
                raise RuntimeError(
                    f"Logical NOT requires a boolean operand, got {operand.type_name}"
                )
            return BooleanValue(not operand.value)
        else:
            raise RuntimeError(f"Unknown unary operator: {operator}")
    
    def visitPrimaryExpression(self, ctx):
        if ctx.getChild(0).getText() == '(':
            return self.visit(ctx.expression())
        
        if ctx.functionCall():
            return self.visit(ctx.functionCall())
        
        if ctx.NUMBER():
            return NumberValue(float(ctx.NUMBER().getText()))
        
        if ctx.STRING():
            return StringValue(ctx.STRING().getText())
        
        if ctx.BOOLEAN():
            return BooleanValue(ctx.BOOLEAN().getText())
        
        if ctx.ID():
            var_name = ctx.ID().getText()
            return self.lookup_variable(var_name)
        
        raise RuntimeError(f"Unknown primary expression: {ctx.getText()}")