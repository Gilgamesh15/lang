# Generated from ./lang/PipingLanguage.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .PipingLanguageParser import PipingLanguageParser
else:
    from PipingLanguageParser import PipingLanguageParser

# This class defines a complete listener for a parse tree produced by PipingLanguageParser.
class PipingLanguageListener(ParseTreeListener):

    # Enter a parse tree produced by PipingLanguageParser#program.
    def enterProgram(self, ctx:PipingLanguageParser.ProgramContext):
        pass

    # Exit a parse tree produced by PipingLanguageParser#program.
    def exitProgram(self, ctx:PipingLanguageParser.ProgramContext):
        pass


    # Enter a parse tree produced by PipingLanguageParser#statement.
    def enterStatement(self, ctx:PipingLanguageParser.StatementContext):
        pass

    # Exit a parse tree produced by PipingLanguageParser#statement.
    def exitStatement(self, ctx:PipingLanguageParser.StatementContext):
        pass


    # Enter a parse tree produced by PipingLanguageParser#tuplePattern.
    def enterTuplePattern(self, ctx:PipingLanguageParser.TuplePatternContext):
        pass

    # Exit a parse tree produced by PipingLanguageParser#tuplePattern.
    def exitTuplePattern(self, ctx:PipingLanguageParser.TuplePatternContext):
        pass


    # Enter a parse tree produced by PipingLanguageParser#functionDef.
    def enterFunctionDef(self, ctx:PipingLanguageParser.FunctionDefContext):
        pass

    # Exit a parse tree produced by PipingLanguageParser#functionDef.
    def exitFunctionDef(self, ctx:PipingLanguageParser.FunctionDefContext):
        pass


    # Enter a parse tree produced by PipingLanguageParser#parameterList.
    def enterParameterList(self, ctx:PipingLanguageParser.ParameterListContext):
        pass

    # Exit a parse tree produced by PipingLanguageParser#parameterList.
    def exitParameterList(self, ctx:PipingLanguageParser.ParameterListContext):
        pass


    # Enter a parse tree produced by PipingLanguageParser#returnStatement.
    def enterReturnStatement(self, ctx:PipingLanguageParser.ReturnStatementContext):
        pass

    # Exit a parse tree produced by PipingLanguageParser#returnStatement.
    def exitReturnStatement(self, ctx:PipingLanguageParser.ReturnStatementContext):
        pass


    # Enter a parse tree produced by PipingLanguageParser#tupleLiteral.
    def enterTupleLiteral(self, ctx:PipingLanguageParser.TupleLiteralContext):
        pass

    # Exit a parse tree produced by PipingLanguageParser#tupleLiteral.
    def exitTupleLiteral(self, ctx:PipingLanguageParser.TupleLiteralContext):
        pass


    # Enter a parse tree produced by PipingLanguageParser#functionCall.
    def enterFunctionCall(self, ctx:PipingLanguageParser.FunctionCallContext):
        pass

    # Exit a parse tree produced by PipingLanguageParser#functionCall.
    def exitFunctionCall(self, ctx:PipingLanguageParser.FunctionCallContext):
        pass


    # Enter a parse tree produced by PipingLanguageParser#argumentList.
    def enterArgumentList(self, ctx:PipingLanguageParser.ArgumentListContext):
        pass

    # Exit a parse tree produced by PipingLanguageParser#argumentList.
    def exitArgumentList(self, ctx:PipingLanguageParser.ArgumentListContext):
        pass


    # Enter a parse tree produced by PipingLanguageParser#ifStatement.
    def enterIfStatement(self, ctx:PipingLanguageParser.IfStatementContext):
        pass

    # Exit a parse tree produced by PipingLanguageParser#ifStatement.
    def exitIfStatement(self, ctx:PipingLanguageParser.IfStatementContext):
        pass


    # Enter a parse tree produced by PipingLanguageParser#elseIfStatement.
    def enterElseIfStatement(self, ctx:PipingLanguageParser.ElseIfStatementContext):
        pass

    # Exit a parse tree produced by PipingLanguageParser#elseIfStatement.
    def exitElseIfStatement(self, ctx:PipingLanguageParser.ElseIfStatementContext):
        pass


    # Enter a parse tree produced by PipingLanguageParser#elseStatement.
    def enterElseStatement(self, ctx:PipingLanguageParser.ElseStatementContext):
        pass

    # Exit a parse tree produced by PipingLanguageParser#elseStatement.
    def exitElseStatement(self, ctx:PipingLanguageParser.ElseStatementContext):
        pass


    # Enter a parse tree produced by PipingLanguageParser#whileStatement.
    def enterWhileStatement(self, ctx:PipingLanguageParser.WhileStatementContext):
        pass

    # Exit a parse tree produced by PipingLanguageParser#whileStatement.
    def exitWhileStatement(self, ctx:PipingLanguageParser.WhileStatementContext):
        pass


    # Enter a parse tree produced by PipingLanguageParser#forStatement.
    def enterForStatement(self, ctx:PipingLanguageParser.ForStatementContext):
        pass

    # Exit a parse tree produced by PipingLanguageParser#forStatement.
    def exitForStatement(self, ctx:PipingLanguageParser.ForStatementContext):
        pass


    # Enter a parse tree produced by PipingLanguageParser#forInit.
    def enterForInit(self, ctx:PipingLanguageParser.ForInitContext):
        pass

    # Exit a parse tree produced by PipingLanguageParser#forInit.
    def exitForInit(self, ctx:PipingLanguageParser.ForInitContext):
        pass


    # Enter a parse tree produced by PipingLanguageParser#forUpdate.
    def enterForUpdate(self, ctx:PipingLanguageParser.ForUpdateContext):
        pass

    # Exit a parse tree produced by PipingLanguageParser#forUpdate.
    def exitForUpdate(self, ctx:PipingLanguageParser.ForUpdateContext):
        pass


    # Enter a parse tree produced by PipingLanguageParser#block.
    def enterBlock(self, ctx:PipingLanguageParser.BlockContext):
        pass

    # Exit a parse tree produced by PipingLanguageParser#block.
    def exitBlock(self, ctx:PipingLanguageParser.BlockContext):
        pass


    # Enter a parse tree produced by PipingLanguageParser#expression.
    def enterExpression(self, ctx:PipingLanguageParser.ExpressionContext):
        pass

    # Exit a parse tree produced by PipingLanguageParser#expression.
    def exitExpression(self, ctx:PipingLanguageParser.ExpressionContext):
        pass


    # Enter a parse tree produced by PipingLanguageParser#pipeExpression.
    def enterPipeExpression(self, ctx:PipingLanguageParser.PipeExpressionContext):
        pass

    # Exit a parse tree produced by PipingLanguageParser#pipeExpression.
    def exitPipeExpression(self, ctx:PipingLanguageParser.PipeExpressionContext):
        pass


    # Enter a parse tree produced by PipingLanguageParser#logicalOrExpression.
    def enterLogicalOrExpression(self, ctx:PipingLanguageParser.LogicalOrExpressionContext):
        pass

    # Exit a parse tree produced by PipingLanguageParser#logicalOrExpression.
    def exitLogicalOrExpression(self, ctx:PipingLanguageParser.LogicalOrExpressionContext):
        pass


    # Enter a parse tree produced by PipingLanguageParser#logicalAndExpression.
    def enterLogicalAndExpression(self, ctx:PipingLanguageParser.LogicalAndExpressionContext):
        pass

    # Exit a parse tree produced by PipingLanguageParser#logicalAndExpression.
    def exitLogicalAndExpression(self, ctx:PipingLanguageParser.LogicalAndExpressionContext):
        pass


    # Enter a parse tree produced by PipingLanguageParser#equalityExpression.
    def enterEqualityExpression(self, ctx:PipingLanguageParser.EqualityExpressionContext):
        pass

    # Exit a parse tree produced by PipingLanguageParser#equalityExpression.
    def exitEqualityExpression(self, ctx:PipingLanguageParser.EqualityExpressionContext):
        pass


    # Enter a parse tree produced by PipingLanguageParser#relationalExpression.
    def enterRelationalExpression(self, ctx:PipingLanguageParser.RelationalExpressionContext):
        pass

    # Exit a parse tree produced by PipingLanguageParser#relationalExpression.
    def exitRelationalExpression(self, ctx:PipingLanguageParser.RelationalExpressionContext):
        pass


    # Enter a parse tree produced by PipingLanguageParser#additiveExpression.
    def enterAdditiveExpression(self, ctx:PipingLanguageParser.AdditiveExpressionContext):
        pass

    # Exit a parse tree produced by PipingLanguageParser#additiveExpression.
    def exitAdditiveExpression(self, ctx:PipingLanguageParser.AdditiveExpressionContext):
        pass


    # Enter a parse tree produced by PipingLanguageParser#multiplicativeExpression.
    def enterMultiplicativeExpression(self, ctx:PipingLanguageParser.MultiplicativeExpressionContext):
        pass

    # Exit a parse tree produced by PipingLanguageParser#multiplicativeExpression.
    def exitMultiplicativeExpression(self, ctx:PipingLanguageParser.MultiplicativeExpressionContext):
        pass


    # Enter a parse tree produced by PipingLanguageParser#unaryExpression.
    def enterUnaryExpression(self, ctx:PipingLanguageParser.UnaryExpressionContext):
        pass

    # Exit a parse tree produced by PipingLanguageParser#unaryExpression.
    def exitUnaryExpression(self, ctx:PipingLanguageParser.UnaryExpressionContext):
        pass


    # Enter a parse tree produced by PipingLanguageParser#primaryExpression.
    def enterPrimaryExpression(self, ctx:PipingLanguageParser.PrimaryExpressionContext):
        pass

    # Exit a parse tree produced by PipingLanguageParser#primaryExpression.
    def exitPrimaryExpression(self, ctx:PipingLanguageParser.PrimaryExpressionContext):
        pass



del PipingLanguageParser