# Generated from ./lang/PipingLanguage.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .PipingLanguageParser import PipingLanguageParser
else:
    from PipingLanguageParser import PipingLanguageParser

# This class defines a complete generic visitor for a parse tree produced by PipingLanguageParser.

class PipingLanguageVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by PipingLanguageParser#program.
    def visitProgram(self, ctx:PipingLanguageParser.ProgramContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PipingLanguageParser#statement.
    def visitStatement(self, ctx:PipingLanguageParser.StatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PipingLanguageParser#tuplePattern.
    def visitTuplePattern(self, ctx:PipingLanguageParser.TuplePatternContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PipingLanguageParser#functionDef.
    def visitFunctionDef(self, ctx:PipingLanguageParser.FunctionDefContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PipingLanguageParser#parameterList.
    def visitParameterList(self, ctx:PipingLanguageParser.ParameterListContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PipingLanguageParser#returnStatement.
    def visitReturnStatement(self, ctx:PipingLanguageParser.ReturnStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PipingLanguageParser#tupleLiteral.
    def visitTupleLiteral(self, ctx:PipingLanguageParser.TupleLiteralContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PipingLanguageParser#functionCall.
    def visitFunctionCall(self, ctx:PipingLanguageParser.FunctionCallContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PipingLanguageParser#argumentList.
    def visitArgumentList(self, ctx:PipingLanguageParser.ArgumentListContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PipingLanguageParser#ifStatement.
    def visitIfStatement(self, ctx:PipingLanguageParser.IfStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PipingLanguageParser#elseIfStatement.
    def visitElseIfStatement(self, ctx:PipingLanguageParser.ElseIfStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PipingLanguageParser#elseStatement.
    def visitElseStatement(self, ctx:PipingLanguageParser.ElseStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PipingLanguageParser#whileStatement.
    def visitWhileStatement(self, ctx:PipingLanguageParser.WhileStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PipingLanguageParser#forStatement.
    def visitForStatement(self, ctx:PipingLanguageParser.ForStatementContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PipingLanguageParser#forInit.
    def visitForInit(self, ctx:PipingLanguageParser.ForInitContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PipingLanguageParser#forUpdate.
    def visitForUpdate(self, ctx:PipingLanguageParser.ForUpdateContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PipingLanguageParser#block.
    def visitBlock(self, ctx:PipingLanguageParser.BlockContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PipingLanguageParser#expression.
    def visitExpression(self, ctx:PipingLanguageParser.ExpressionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PipingLanguageParser#pipeExpression.
    def visitPipeExpression(self, ctx:PipingLanguageParser.PipeExpressionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PipingLanguageParser#logicalOrExpression.
    def visitLogicalOrExpression(self, ctx:PipingLanguageParser.LogicalOrExpressionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PipingLanguageParser#logicalAndExpression.
    def visitLogicalAndExpression(self, ctx:PipingLanguageParser.LogicalAndExpressionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PipingLanguageParser#equalityExpression.
    def visitEqualityExpression(self, ctx:PipingLanguageParser.EqualityExpressionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PipingLanguageParser#relationalExpression.
    def visitRelationalExpression(self, ctx:PipingLanguageParser.RelationalExpressionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PipingLanguageParser#additiveExpression.
    def visitAdditiveExpression(self, ctx:PipingLanguageParser.AdditiveExpressionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PipingLanguageParser#multiplicativeExpression.
    def visitMultiplicativeExpression(self, ctx:PipingLanguageParser.MultiplicativeExpressionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PipingLanguageParser#unaryExpression.
    def visitUnaryExpression(self, ctx:PipingLanguageParser.UnaryExpressionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PipingLanguageParser#primaryExpression.
    def visitPrimaryExpression(self, ctx:PipingLanguageParser.PrimaryExpressionContext):
        return self.visitChildren(ctx)



del PipingLanguageParser