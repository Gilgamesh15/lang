# Generated from ./lang/PipingLanguage.g4 by ANTLR 4.13.2
# encoding: utf-8
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
	from typing import TextIO
else:
	from typing.io import TextIO

def serializedATN():
    return [
        4,1,34,330,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,7,
        6,2,7,7,7,2,8,7,8,2,9,7,9,2,10,7,10,2,11,7,11,2,12,7,12,2,13,7,13,
        2,14,7,14,2,15,7,15,2,16,7,16,2,17,7,17,2,18,7,18,2,19,7,19,2,20,
        7,20,2,21,7,21,2,22,7,22,2,23,7,23,2,24,7,24,2,25,7,25,2,26,7,26,
        1,0,4,0,56,8,0,11,0,12,0,57,1,0,1,0,1,1,1,1,1,1,1,1,1,1,1,1,1,1,
        1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,
        1,1,1,1,1,1,3,1,88,8,1,1,2,1,2,1,2,1,2,4,2,94,8,2,11,2,12,2,95,1,
        2,1,2,1,3,1,3,1,3,3,3,103,8,3,1,3,1,3,1,3,1,4,1,4,1,4,5,4,111,8,
        4,10,4,12,4,114,9,4,1,5,1,5,1,5,1,5,1,5,1,5,1,5,1,5,3,5,124,8,5,
        1,6,1,6,1,6,1,6,4,6,130,8,6,11,6,12,6,131,1,6,1,6,1,7,1,7,1,7,3,
        7,139,8,7,1,7,1,7,1,8,1,8,1,8,5,8,146,8,8,10,8,12,8,149,9,8,1,9,
        1,9,1,9,1,9,1,9,1,9,5,9,157,8,9,10,9,12,9,160,9,9,1,9,3,9,163,8,
        9,1,10,1,10,1,10,1,10,1,10,1,10,1,10,1,11,1,11,1,11,1,12,1,12,1,
        12,1,12,1,12,1,12,1,13,1,13,1,13,1,13,1,13,3,13,186,8,13,1,13,1,
        13,1,13,1,13,1,13,1,14,1,14,1,14,1,14,1,14,3,14,198,8,14,1,15,1,
        15,1,15,1,15,3,15,204,8,15,1,16,1,16,5,16,208,8,16,10,16,12,16,211,
        9,16,1,16,1,16,1,17,1,17,1,18,1,18,1,18,1,18,1,18,1,18,5,18,223,
        8,18,10,18,12,18,226,9,18,1,19,1,19,1,19,1,19,1,19,1,19,5,19,234,
        8,19,10,19,12,19,237,9,19,1,20,1,20,1,20,1,20,1,20,1,20,5,20,245,
        8,20,10,20,12,20,248,9,20,1,21,1,21,1,21,1,21,1,21,1,21,1,21,1,21,
        1,21,5,21,259,8,21,10,21,12,21,262,9,21,1,22,1,22,1,22,1,22,1,22,
        1,22,1,22,1,22,1,22,1,22,1,22,1,22,1,22,1,22,1,22,5,22,279,8,22,
        10,22,12,22,282,9,22,1,23,1,23,1,23,1,23,1,23,1,23,1,23,1,23,1,23,
        5,23,293,8,23,10,23,12,23,296,9,23,1,24,1,24,1,24,1,24,1,24,1,24,
        1,24,1,24,1,24,5,24,307,8,24,10,24,12,24,310,9,24,1,25,1,25,1,25,
        1,25,1,25,3,25,317,8,25,1,26,1,26,1,26,1,26,1,26,1,26,1,26,1,26,
        1,26,3,26,328,8,26,1,26,0,7,36,38,40,42,44,46,48,27,0,2,4,6,8,10,
        12,14,16,18,20,22,24,26,28,30,32,34,36,38,40,42,44,46,48,50,52,0,
        0,345,0,55,1,0,0,0,2,87,1,0,0,0,4,89,1,0,0,0,6,99,1,0,0,0,8,107,
        1,0,0,0,10,123,1,0,0,0,12,125,1,0,0,0,14,135,1,0,0,0,16,142,1,0,
        0,0,18,150,1,0,0,0,20,164,1,0,0,0,22,171,1,0,0,0,24,174,1,0,0,0,
        26,180,1,0,0,0,28,197,1,0,0,0,30,203,1,0,0,0,32,205,1,0,0,0,34,214,
        1,0,0,0,36,216,1,0,0,0,38,227,1,0,0,0,40,238,1,0,0,0,42,249,1,0,
        0,0,44,263,1,0,0,0,46,283,1,0,0,0,48,297,1,0,0,0,50,316,1,0,0,0,
        52,327,1,0,0,0,54,56,3,2,1,0,55,54,1,0,0,0,56,57,1,0,0,0,57,55,1,
        0,0,0,57,58,1,0,0,0,58,59,1,0,0,0,59,60,5,0,0,1,60,1,1,0,0,0,61,
        62,5,1,0,0,62,63,3,4,2,0,63,64,5,2,0,0,64,65,3,34,17,0,65,66,5,3,
        0,0,66,88,1,0,0,0,67,68,5,1,0,0,68,69,5,32,0,0,69,70,5,2,0,0,70,
        71,3,34,17,0,71,72,5,3,0,0,72,88,1,0,0,0,73,74,5,32,0,0,74,75,5,
        2,0,0,75,76,3,34,17,0,76,77,5,3,0,0,77,88,1,0,0,0,78,88,3,18,9,0,
        79,88,3,24,12,0,80,88,3,26,13,0,81,88,3,6,3,0,82,88,3,10,5,0,83,
        84,3,14,7,0,84,85,5,3,0,0,85,88,1,0,0,0,86,88,3,32,16,0,87,61,1,
        0,0,0,87,67,1,0,0,0,87,73,1,0,0,0,87,78,1,0,0,0,87,79,1,0,0,0,87,
        80,1,0,0,0,87,81,1,0,0,0,87,82,1,0,0,0,87,83,1,0,0,0,87,86,1,0,0,
        0,88,3,1,0,0,0,89,90,5,4,0,0,90,93,5,32,0,0,91,92,5,5,0,0,92,94,
        5,32,0,0,93,91,1,0,0,0,94,95,1,0,0,0,95,93,1,0,0,0,95,96,1,0,0,0,
        96,97,1,0,0,0,97,98,5,6,0,0,98,5,1,0,0,0,99,100,5,31,0,0,100,102,
        5,4,0,0,101,103,3,8,4,0,102,101,1,0,0,0,102,103,1,0,0,0,103,104,
        1,0,0,0,104,105,5,6,0,0,105,106,3,32,16,0,106,7,1,0,0,0,107,112,
        5,32,0,0,108,109,5,5,0,0,109,111,5,32,0,0,110,108,1,0,0,0,111,114,
        1,0,0,0,112,110,1,0,0,0,112,113,1,0,0,0,113,9,1,0,0,0,114,112,1,
        0,0,0,115,116,5,7,0,0,116,117,3,12,6,0,117,118,5,3,0,0,118,124,1,
        0,0,0,119,120,5,7,0,0,120,121,3,34,17,0,121,122,5,3,0,0,122,124,
        1,0,0,0,123,115,1,0,0,0,123,119,1,0,0,0,124,11,1,0,0,0,125,126,5,
        4,0,0,126,129,3,34,17,0,127,128,5,5,0,0,128,130,3,34,17,0,129,127,
        1,0,0,0,130,131,1,0,0,0,131,129,1,0,0,0,131,132,1,0,0,0,132,133,
        1,0,0,0,133,134,5,6,0,0,134,13,1,0,0,0,135,136,5,31,0,0,136,138,
        5,4,0,0,137,139,3,16,8,0,138,137,1,0,0,0,138,139,1,0,0,0,139,140,
        1,0,0,0,140,141,5,6,0,0,141,15,1,0,0,0,142,147,3,34,17,0,143,144,
        5,5,0,0,144,146,3,34,17,0,145,143,1,0,0,0,146,149,1,0,0,0,147,145,
        1,0,0,0,147,148,1,0,0,0,148,17,1,0,0,0,149,147,1,0,0,0,150,151,5,
        8,0,0,151,152,5,4,0,0,152,153,3,34,17,0,153,154,5,6,0,0,154,158,
        3,32,16,0,155,157,3,20,10,0,156,155,1,0,0,0,157,160,1,0,0,0,158,
        156,1,0,0,0,158,159,1,0,0,0,159,162,1,0,0,0,160,158,1,0,0,0,161,
        163,3,22,11,0,162,161,1,0,0,0,162,163,1,0,0,0,163,19,1,0,0,0,164,
        165,5,9,0,0,165,166,5,8,0,0,166,167,5,4,0,0,167,168,3,34,17,0,168,
        169,5,6,0,0,169,170,3,32,16,0,170,21,1,0,0,0,171,172,5,9,0,0,172,
        173,3,32,16,0,173,23,1,0,0,0,174,175,5,10,0,0,175,176,5,4,0,0,176,
        177,3,34,17,0,177,178,5,6,0,0,178,179,3,32,16,0,179,25,1,0,0,0,180,
        181,5,11,0,0,181,182,5,4,0,0,182,183,3,28,14,0,183,185,5,3,0,0,184,
        186,3,34,17,0,185,184,1,0,0,0,185,186,1,0,0,0,186,187,1,0,0,0,187,
        188,5,3,0,0,188,189,3,30,15,0,189,190,5,6,0,0,190,191,3,32,16,0,
        191,27,1,0,0,0,192,193,5,1,0,0,193,194,5,32,0,0,194,195,5,2,0,0,
        195,198,3,34,17,0,196,198,1,0,0,0,197,192,1,0,0,0,197,196,1,0,0,
        0,198,29,1,0,0,0,199,200,5,32,0,0,200,201,5,2,0,0,201,204,3,34,17,
        0,202,204,1,0,0,0,203,199,1,0,0,0,203,202,1,0,0,0,204,31,1,0,0,0,
        205,209,5,12,0,0,206,208,3,2,1,0,207,206,1,0,0,0,208,211,1,0,0,0,
        209,207,1,0,0,0,209,210,1,0,0,0,210,212,1,0,0,0,211,209,1,0,0,0,
        212,213,5,13,0,0,213,33,1,0,0,0,214,215,3,36,18,0,215,35,1,0,0,0,
        216,217,6,18,-1,0,217,218,3,38,19,0,218,224,1,0,0,0,219,220,10,2,
        0,0,220,221,5,14,0,0,221,223,3,14,7,0,222,219,1,0,0,0,223,226,1,
        0,0,0,224,222,1,0,0,0,224,225,1,0,0,0,225,37,1,0,0,0,226,224,1,0,
        0,0,227,228,6,19,-1,0,228,229,3,40,20,0,229,235,1,0,0,0,230,231,
        10,2,0,0,231,232,5,15,0,0,232,234,3,40,20,0,233,230,1,0,0,0,234,
        237,1,0,0,0,235,233,1,0,0,0,235,236,1,0,0,0,236,39,1,0,0,0,237,235,
        1,0,0,0,238,239,6,20,-1,0,239,240,3,42,21,0,240,246,1,0,0,0,241,
        242,10,2,0,0,242,243,5,16,0,0,243,245,3,42,21,0,244,241,1,0,0,0,
        245,248,1,0,0,0,246,244,1,0,0,0,246,247,1,0,0,0,247,41,1,0,0,0,248,
        246,1,0,0,0,249,250,6,21,-1,0,250,251,3,44,22,0,251,260,1,0,0,0,
        252,253,10,3,0,0,253,254,5,17,0,0,254,259,3,44,22,0,255,256,10,2,
        0,0,256,257,5,18,0,0,257,259,3,44,22,0,258,252,1,0,0,0,258,255,1,
        0,0,0,259,262,1,0,0,0,260,258,1,0,0,0,260,261,1,0,0,0,261,43,1,0,
        0,0,262,260,1,0,0,0,263,264,6,22,-1,0,264,265,3,46,23,0,265,280,
        1,0,0,0,266,267,10,5,0,0,267,268,5,19,0,0,268,279,3,46,23,0,269,
        270,10,4,0,0,270,271,5,20,0,0,271,279,3,46,23,0,272,273,10,3,0,0,
        273,274,5,21,0,0,274,279,3,46,23,0,275,276,10,2,0,0,276,277,5,22,
        0,0,277,279,3,46,23,0,278,266,1,0,0,0,278,269,1,0,0,0,278,272,1,
        0,0,0,278,275,1,0,0,0,279,282,1,0,0,0,280,278,1,0,0,0,280,281,1,
        0,0,0,281,45,1,0,0,0,282,280,1,0,0,0,283,284,6,23,-1,0,284,285,3,
        48,24,0,285,294,1,0,0,0,286,287,10,3,0,0,287,288,5,23,0,0,288,293,
        3,48,24,0,289,290,10,2,0,0,290,291,5,24,0,0,291,293,3,48,24,0,292,
        286,1,0,0,0,292,289,1,0,0,0,293,296,1,0,0,0,294,292,1,0,0,0,294,
        295,1,0,0,0,295,47,1,0,0,0,296,294,1,0,0,0,297,298,6,24,-1,0,298,
        299,3,50,25,0,299,308,1,0,0,0,300,301,10,3,0,0,301,302,5,25,0,0,
        302,307,3,50,25,0,303,304,10,2,0,0,304,305,5,26,0,0,305,307,3,50,
        25,0,306,300,1,0,0,0,306,303,1,0,0,0,307,310,1,0,0,0,308,306,1,0,
        0,0,308,309,1,0,0,0,309,49,1,0,0,0,310,308,1,0,0,0,311,312,5,27,
        0,0,312,317,3,50,25,0,313,314,5,24,0,0,314,317,3,50,25,0,315,317,
        3,52,26,0,316,311,1,0,0,0,316,313,1,0,0,0,316,315,1,0,0,0,317,51,
        1,0,0,0,318,319,5,4,0,0,319,320,3,34,17,0,320,321,5,6,0,0,321,328,
        1,0,0,0,322,328,3,14,7,0,323,328,5,29,0,0,324,328,5,30,0,0,325,328,
        5,28,0,0,326,328,5,32,0,0,327,318,1,0,0,0,327,322,1,0,0,0,327,323,
        1,0,0,0,327,324,1,0,0,0,327,325,1,0,0,0,327,326,1,0,0,0,328,53,1,
        0,0,0,28,57,87,95,102,112,123,131,138,147,158,162,185,197,203,209,
        224,235,246,258,260,278,280,292,294,306,308,316,327
    ]

class PipingLanguageParser ( Parser ):

    grammarFileName = "PipingLanguage.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'var'", "'='", "';'", "'('", "','", "')'", 
                     "'return'", "'if'", "'else'", "'while'", "'for'", "'{'", 
                     "'}'", "'|>'", "'||'", "'&&'", "'=='", "'!='", "'<'", 
                     "'>'", "'<='", "'>='", "'+'", "'-'", "'*'", "'/'", 
                     "'!'" ]

    symbolicNames = [ "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "BOOLEAN", "NUMBER", "STRING", "FUNC_ID", "ID", "WS", 
                      "COMMENT" ]

    RULE_program = 0
    RULE_statement = 1
    RULE_tuplePattern = 2
    RULE_functionDef = 3
    RULE_parameterList = 4
    RULE_returnStatement = 5
    RULE_tupleLiteral = 6
    RULE_functionCall = 7
    RULE_argumentList = 8
    RULE_ifStatement = 9
    RULE_elseIfStatement = 10
    RULE_elseStatement = 11
    RULE_whileStatement = 12
    RULE_forStatement = 13
    RULE_forInit = 14
    RULE_forUpdate = 15
    RULE_block = 16
    RULE_expression = 17
    RULE_pipeExpression = 18
    RULE_logicalOrExpression = 19
    RULE_logicalAndExpression = 20
    RULE_equalityExpression = 21
    RULE_relationalExpression = 22
    RULE_additiveExpression = 23
    RULE_multiplicativeExpression = 24
    RULE_unaryExpression = 25
    RULE_primaryExpression = 26

    ruleNames =  [ "program", "statement", "tuplePattern", "functionDef", 
                   "parameterList", "returnStatement", "tupleLiteral", "functionCall", 
                   "argumentList", "ifStatement", "elseIfStatement", "elseStatement", 
                   "whileStatement", "forStatement", "forInit", "forUpdate", 
                   "block", "expression", "pipeExpression", "logicalOrExpression", 
                   "logicalAndExpression", "equalityExpression", "relationalExpression", 
                   "additiveExpression", "multiplicativeExpression", "unaryExpression", 
                   "primaryExpression" ]

    EOF = Token.EOF
    T__0=1
    T__1=2
    T__2=3
    T__3=4
    T__4=5
    T__5=6
    T__6=7
    T__7=8
    T__8=9
    T__9=10
    T__10=11
    T__11=12
    T__12=13
    T__13=14
    T__14=15
    T__15=16
    T__16=17
    T__17=18
    T__18=19
    T__19=20
    T__20=21
    T__21=22
    T__22=23
    T__23=24
    T__24=25
    T__25=26
    T__26=27
    BOOLEAN=28
    NUMBER=29
    STRING=30
    FUNC_ID=31
    ID=32
    WS=33
    COMMENT=34

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.2")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class ProgramContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def EOF(self):
            return self.getToken(PipingLanguageParser.EOF, 0)

        def statement(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(PipingLanguageParser.StatementContext)
            else:
                return self.getTypedRuleContext(PipingLanguageParser.StatementContext,i)


        def getRuleIndex(self):
            return PipingLanguageParser.RULE_program

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterProgram" ):
                listener.enterProgram(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitProgram" ):
                listener.exitProgram(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitProgram" ):
                return visitor.visitProgram(self)
            else:
                return visitor.visitChildren(self)




    def program(self):

        localctx = PipingLanguageParser.ProgramContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_program)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 55 
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while True:
                self.state = 54
                self.statement()
                self.state = 57 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if not ((((_la) & ~0x3f) == 0 and ((1 << _la) & 6442458498) != 0)):
                    break

            self.state = 59
            self.match(PipingLanguageParser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class StatementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def tuplePattern(self):
            return self.getTypedRuleContext(PipingLanguageParser.TuplePatternContext,0)


        def expression(self):
            return self.getTypedRuleContext(PipingLanguageParser.ExpressionContext,0)


        def ID(self):
            return self.getToken(PipingLanguageParser.ID, 0)

        def ifStatement(self):
            return self.getTypedRuleContext(PipingLanguageParser.IfStatementContext,0)


        def whileStatement(self):
            return self.getTypedRuleContext(PipingLanguageParser.WhileStatementContext,0)


        def forStatement(self):
            return self.getTypedRuleContext(PipingLanguageParser.ForStatementContext,0)


        def functionDef(self):
            return self.getTypedRuleContext(PipingLanguageParser.FunctionDefContext,0)


        def returnStatement(self):
            return self.getTypedRuleContext(PipingLanguageParser.ReturnStatementContext,0)


        def functionCall(self):
            return self.getTypedRuleContext(PipingLanguageParser.FunctionCallContext,0)


        def block(self):
            return self.getTypedRuleContext(PipingLanguageParser.BlockContext,0)


        def getRuleIndex(self):
            return PipingLanguageParser.RULE_statement

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterStatement" ):
                listener.enterStatement(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitStatement" ):
                listener.exitStatement(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitStatement" ):
                return visitor.visitStatement(self)
            else:
                return visitor.visitChildren(self)




    def statement(self):

        localctx = PipingLanguageParser.StatementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_statement)
        try:
            self.state = 87
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,1,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 61
                self.match(PipingLanguageParser.T__0)
                self.state = 62
                self.tuplePattern()
                self.state = 63
                self.match(PipingLanguageParser.T__1)
                self.state = 64
                self.expression()
                self.state = 65
                self.match(PipingLanguageParser.T__2)
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 67
                self.match(PipingLanguageParser.T__0)
                self.state = 68
                self.match(PipingLanguageParser.ID)
                self.state = 69
                self.match(PipingLanguageParser.T__1)
                self.state = 70
                self.expression()
                self.state = 71
                self.match(PipingLanguageParser.T__2)
                pass

            elif la_ == 3:
                self.enterOuterAlt(localctx, 3)
                self.state = 73
                self.match(PipingLanguageParser.ID)
                self.state = 74
                self.match(PipingLanguageParser.T__1)
                self.state = 75
                self.expression()
                self.state = 76
                self.match(PipingLanguageParser.T__2)
                pass

            elif la_ == 4:
                self.enterOuterAlt(localctx, 4)
                self.state = 78
                self.ifStatement()
                pass

            elif la_ == 5:
                self.enterOuterAlt(localctx, 5)
                self.state = 79
                self.whileStatement()
                pass

            elif la_ == 6:
                self.enterOuterAlt(localctx, 6)
                self.state = 80
                self.forStatement()
                pass

            elif la_ == 7:
                self.enterOuterAlt(localctx, 7)
                self.state = 81
                self.functionDef()
                pass

            elif la_ == 8:
                self.enterOuterAlt(localctx, 8)
                self.state = 82
                self.returnStatement()
                pass

            elif la_ == 9:
                self.enterOuterAlt(localctx, 9)
                self.state = 83
                self.functionCall()
                self.state = 84
                self.match(PipingLanguageParser.T__2)
                pass

            elif la_ == 10:
                self.enterOuterAlt(localctx, 10)
                self.state = 86
                self.block()
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class TuplePatternContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self, i:int=None):
            if i is None:
                return self.getTokens(PipingLanguageParser.ID)
            else:
                return self.getToken(PipingLanguageParser.ID, i)

        def getRuleIndex(self):
            return PipingLanguageParser.RULE_tuplePattern

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterTuplePattern" ):
                listener.enterTuplePattern(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitTuplePattern" ):
                listener.exitTuplePattern(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitTuplePattern" ):
                return visitor.visitTuplePattern(self)
            else:
                return visitor.visitChildren(self)




    def tuplePattern(self):

        localctx = PipingLanguageParser.TuplePatternContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_tuplePattern)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 89
            self.match(PipingLanguageParser.T__3)
            self.state = 90
            self.match(PipingLanguageParser.ID)
            self.state = 93 
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while True:
                self.state = 91
                self.match(PipingLanguageParser.T__4)
                self.state = 92
                self.match(PipingLanguageParser.ID)
                self.state = 95 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if not (_la==5):
                    break

            self.state = 97
            self.match(PipingLanguageParser.T__5)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class FunctionDefContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def FUNC_ID(self):
            return self.getToken(PipingLanguageParser.FUNC_ID, 0)

        def block(self):
            return self.getTypedRuleContext(PipingLanguageParser.BlockContext,0)


        def parameterList(self):
            return self.getTypedRuleContext(PipingLanguageParser.ParameterListContext,0)


        def getRuleIndex(self):
            return PipingLanguageParser.RULE_functionDef

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterFunctionDef" ):
                listener.enterFunctionDef(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitFunctionDef" ):
                listener.exitFunctionDef(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitFunctionDef" ):
                return visitor.visitFunctionDef(self)
            else:
                return visitor.visitChildren(self)




    def functionDef(self):

        localctx = PipingLanguageParser.FunctionDefContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_functionDef)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 99
            self.match(PipingLanguageParser.FUNC_ID)
            self.state = 100
            self.match(PipingLanguageParser.T__3)
            self.state = 102
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==32:
                self.state = 101
                self.parameterList()


            self.state = 104
            self.match(PipingLanguageParser.T__5)
            self.state = 105
            self.block()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ParameterListContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self, i:int=None):
            if i is None:
                return self.getTokens(PipingLanguageParser.ID)
            else:
                return self.getToken(PipingLanguageParser.ID, i)

        def getRuleIndex(self):
            return PipingLanguageParser.RULE_parameterList

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterParameterList" ):
                listener.enterParameterList(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitParameterList" ):
                listener.exitParameterList(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitParameterList" ):
                return visitor.visitParameterList(self)
            else:
                return visitor.visitChildren(self)




    def parameterList(self):

        localctx = PipingLanguageParser.ParameterListContext(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_parameterList)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 107
            self.match(PipingLanguageParser.ID)
            self.state = 112
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==5:
                self.state = 108
                self.match(PipingLanguageParser.T__4)
                self.state = 109
                self.match(PipingLanguageParser.ID)
                self.state = 114
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ReturnStatementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def tupleLiteral(self):
            return self.getTypedRuleContext(PipingLanguageParser.TupleLiteralContext,0)


        def expression(self):
            return self.getTypedRuleContext(PipingLanguageParser.ExpressionContext,0)


        def getRuleIndex(self):
            return PipingLanguageParser.RULE_returnStatement

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterReturnStatement" ):
                listener.enterReturnStatement(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitReturnStatement" ):
                listener.exitReturnStatement(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitReturnStatement" ):
                return visitor.visitReturnStatement(self)
            else:
                return visitor.visitChildren(self)




    def returnStatement(self):

        localctx = PipingLanguageParser.ReturnStatementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 10, self.RULE_returnStatement)
        try:
            self.state = 123
            self._errHandler.sync(self)
            la_ = self._interp.adaptivePredict(self._input,5,self._ctx)
            if la_ == 1:
                self.enterOuterAlt(localctx, 1)
                self.state = 115
                self.match(PipingLanguageParser.T__6)
                self.state = 116
                self.tupleLiteral()
                self.state = 117
                self.match(PipingLanguageParser.T__2)
                pass

            elif la_ == 2:
                self.enterOuterAlt(localctx, 2)
                self.state = 119
                self.match(PipingLanguageParser.T__6)
                self.state = 120
                self.expression()
                self.state = 121
                self.match(PipingLanguageParser.T__2)
                pass


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class TupleLiteralContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expression(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(PipingLanguageParser.ExpressionContext)
            else:
                return self.getTypedRuleContext(PipingLanguageParser.ExpressionContext,i)


        def getRuleIndex(self):
            return PipingLanguageParser.RULE_tupleLiteral

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterTupleLiteral" ):
                listener.enterTupleLiteral(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitTupleLiteral" ):
                listener.exitTupleLiteral(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitTupleLiteral" ):
                return visitor.visitTupleLiteral(self)
            else:
                return visitor.visitChildren(self)




    def tupleLiteral(self):

        localctx = PipingLanguageParser.TupleLiteralContext(self, self._ctx, self.state)
        self.enterRule(localctx, 12, self.RULE_tupleLiteral)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 125
            self.match(PipingLanguageParser.T__3)
            self.state = 126
            self.expression()
            self.state = 129 
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while True:
                self.state = 127
                self.match(PipingLanguageParser.T__4)
                self.state = 128
                self.expression()
                self.state = 131 
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if not (_la==5):
                    break

            self.state = 133
            self.match(PipingLanguageParser.T__5)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class FunctionCallContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def FUNC_ID(self):
            return self.getToken(PipingLanguageParser.FUNC_ID, 0)

        def argumentList(self):
            return self.getTypedRuleContext(PipingLanguageParser.ArgumentListContext,0)


        def getRuleIndex(self):
            return PipingLanguageParser.RULE_functionCall

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterFunctionCall" ):
                listener.enterFunctionCall(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitFunctionCall" ):
                listener.exitFunctionCall(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitFunctionCall" ):
                return visitor.visitFunctionCall(self)
            else:
                return visitor.visitChildren(self)




    def functionCall(self):

        localctx = PipingLanguageParser.FunctionCallContext(self, self._ctx, self.state)
        self.enterRule(localctx, 14, self.RULE_functionCall)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 135
            self.match(PipingLanguageParser.FUNC_ID)
            self.state = 136
            self.match(PipingLanguageParser.T__3)
            self.state = 138
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 8472494096) != 0):
                self.state = 137
                self.argumentList()


            self.state = 140
            self.match(PipingLanguageParser.T__5)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ArgumentListContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expression(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(PipingLanguageParser.ExpressionContext)
            else:
                return self.getTypedRuleContext(PipingLanguageParser.ExpressionContext,i)


        def getRuleIndex(self):
            return PipingLanguageParser.RULE_argumentList

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterArgumentList" ):
                listener.enterArgumentList(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitArgumentList" ):
                listener.exitArgumentList(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitArgumentList" ):
                return visitor.visitArgumentList(self)
            else:
                return visitor.visitChildren(self)




    def argumentList(self):

        localctx = PipingLanguageParser.ArgumentListContext(self, self._ctx, self.state)
        self.enterRule(localctx, 16, self.RULE_argumentList)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 142
            self.expression()
            self.state = 147
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==5:
                self.state = 143
                self.match(PipingLanguageParser.T__4)
                self.state = 144
                self.expression()
                self.state = 149
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class IfStatementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expression(self):
            return self.getTypedRuleContext(PipingLanguageParser.ExpressionContext,0)


        def block(self):
            return self.getTypedRuleContext(PipingLanguageParser.BlockContext,0)


        def elseIfStatement(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(PipingLanguageParser.ElseIfStatementContext)
            else:
                return self.getTypedRuleContext(PipingLanguageParser.ElseIfStatementContext,i)


        def elseStatement(self):
            return self.getTypedRuleContext(PipingLanguageParser.ElseStatementContext,0)


        def getRuleIndex(self):
            return PipingLanguageParser.RULE_ifStatement

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterIfStatement" ):
                listener.enterIfStatement(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitIfStatement" ):
                listener.exitIfStatement(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitIfStatement" ):
                return visitor.visitIfStatement(self)
            else:
                return visitor.visitChildren(self)




    def ifStatement(self):

        localctx = PipingLanguageParser.IfStatementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 18, self.RULE_ifStatement)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 150
            self.match(PipingLanguageParser.T__7)
            self.state = 151
            self.match(PipingLanguageParser.T__3)
            self.state = 152
            self.expression()
            self.state = 153
            self.match(PipingLanguageParser.T__5)
            self.state = 154
            self.block()
            self.state = 158
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,9,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    self.state = 155
                    self.elseIfStatement() 
                self.state = 160
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,9,self._ctx)

            self.state = 162
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==9:
                self.state = 161
                self.elseStatement()


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ElseIfStatementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expression(self):
            return self.getTypedRuleContext(PipingLanguageParser.ExpressionContext,0)


        def block(self):
            return self.getTypedRuleContext(PipingLanguageParser.BlockContext,0)


        def getRuleIndex(self):
            return PipingLanguageParser.RULE_elseIfStatement

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterElseIfStatement" ):
                listener.enterElseIfStatement(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitElseIfStatement" ):
                listener.exitElseIfStatement(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitElseIfStatement" ):
                return visitor.visitElseIfStatement(self)
            else:
                return visitor.visitChildren(self)




    def elseIfStatement(self):

        localctx = PipingLanguageParser.ElseIfStatementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 20, self.RULE_elseIfStatement)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 164
            self.match(PipingLanguageParser.T__8)
            self.state = 165
            self.match(PipingLanguageParser.T__7)
            self.state = 166
            self.match(PipingLanguageParser.T__3)
            self.state = 167
            self.expression()
            self.state = 168
            self.match(PipingLanguageParser.T__5)
            self.state = 169
            self.block()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ElseStatementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def block(self):
            return self.getTypedRuleContext(PipingLanguageParser.BlockContext,0)


        def getRuleIndex(self):
            return PipingLanguageParser.RULE_elseStatement

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterElseStatement" ):
                listener.enterElseStatement(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitElseStatement" ):
                listener.exitElseStatement(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitElseStatement" ):
                return visitor.visitElseStatement(self)
            else:
                return visitor.visitChildren(self)




    def elseStatement(self):

        localctx = PipingLanguageParser.ElseStatementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 22, self.RULE_elseStatement)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 171
            self.match(PipingLanguageParser.T__8)
            self.state = 172
            self.block()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class WhileStatementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expression(self):
            return self.getTypedRuleContext(PipingLanguageParser.ExpressionContext,0)


        def block(self):
            return self.getTypedRuleContext(PipingLanguageParser.BlockContext,0)


        def getRuleIndex(self):
            return PipingLanguageParser.RULE_whileStatement

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterWhileStatement" ):
                listener.enterWhileStatement(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitWhileStatement" ):
                listener.exitWhileStatement(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitWhileStatement" ):
                return visitor.visitWhileStatement(self)
            else:
                return visitor.visitChildren(self)




    def whileStatement(self):

        localctx = PipingLanguageParser.WhileStatementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 24, self.RULE_whileStatement)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 174
            self.match(PipingLanguageParser.T__9)
            self.state = 175
            self.match(PipingLanguageParser.T__3)
            self.state = 176
            self.expression()
            self.state = 177
            self.match(PipingLanguageParser.T__5)
            self.state = 178
            self.block()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ForStatementContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def forInit(self):
            return self.getTypedRuleContext(PipingLanguageParser.ForInitContext,0)


        def forUpdate(self):
            return self.getTypedRuleContext(PipingLanguageParser.ForUpdateContext,0)


        def block(self):
            return self.getTypedRuleContext(PipingLanguageParser.BlockContext,0)


        def expression(self):
            return self.getTypedRuleContext(PipingLanguageParser.ExpressionContext,0)


        def getRuleIndex(self):
            return PipingLanguageParser.RULE_forStatement

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterForStatement" ):
                listener.enterForStatement(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitForStatement" ):
                listener.exitForStatement(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitForStatement" ):
                return visitor.visitForStatement(self)
            else:
                return visitor.visitChildren(self)




    def forStatement(self):

        localctx = PipingLanguageParser.ForStatementContext(self, self._ctx, self.state)
        self.enterRule(localctx, 26, self.RULE_forStatement)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 180
            self.match(PipingLanguageParser.T__10)
            self.state = 181
            self.match(PipingLanguageParser.T__3)
            self.state = 182
            self.forInit()
            self.state = 183
            self.match(PipingLanguageParser.T__2)
            self.state = 185
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 8472494096) != 0):
                self.state = 184
                self.expression()


            self.state = 187
            self.match(PipingLanguageParser.T__2)
            self.state = 188
            self.forUpdate()
            self.state = 189
            self.match(PipingLanguageParser.T__5)
            self.state = 190
            self.block()
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ForInitContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(PipingLanguageParser.ID, 0)

        def expression(self):
            return self.getTypedRuleContext(PipingLanguageParser.ExpressionContext,0)


        def getRuleIndex(self):
            return PipingLanguageParser.RULE_forInit

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterForInit" ):
                listener.enterForInit(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitForInit" ):
                listener.exitForInit(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitForInit" ):
                return visitor.visitForInit(self)
            else:
                return visitor.visitChildren(self)




    def forInit(self):

        localctx = PipingLanguageParser.ForInitContext(self, self._ctx, self.state)
        self.enterRule(localctx, 28, self.RULE_forInit)
        try:
            self.state = 197
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [1]:
                self.enterOuterAlt(localctx, 1)
                self.state = 192
                self.match(PipingLanguageParser.T__0)
                self.state = 193
                self.match(PipingLanguageParser.ID)
                self.state = 194
                self.match(PipingLanguageParser.T__1)
                self.state = 195
                self.expression()
                pass
            elif token in [3]:
                self.enterOuterAlt(localctx, 2)

                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ForUpdateContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def ID(self):
            return self.getToken(PipingLanguageParser.ID, 0)

        def expression(self):
            return self.getTypedRuleContext(PipingLanguageParser.ExpressionContext,0)


        def getRuleIndex(self):
            return PipingLanguageParser.RULE_forUpdate

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterForUpdate" ):
                listener.enterForUpdate(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitForUpdate" ):
                listener.exitForUpdate(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitForUpdate" ):
                return visitor.visitForUpdate(self)
            else:
                return visitor.visitChildren(self)




    def forUpdate(self):

        localctx = PipingLanguageParser.ForUpdateContext(self, self._ctx, self.state)
        self.enterRule(localctx, 30, self.RULE_forUpdate)
        try:
            self.state = 203
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [32]:
                self.enterOuterAlt(localctx, 1)
                self.state = 199
                self.match(PipingLanguageParser.ID)
                self.state = 200
                self.match(PipingLanguageParser.T__1)
                self.state = 201
                self.expression()
                pass
            elif token in [6]:
                self.enterOuterAlt(localctx, 2)

                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class BlockContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def statement(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(PipingLanguageParser.StatementContext)
            else:
                return self.getTypedRuleContext(PipingLanguageParser.StatementContext,i)


        def getRuleIndex(self):
            return PipingLanguageParser.RULE_block

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterBlock" ):
                listener.enterBlock(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitBlock" ):
                listener.exitBlock(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitBlock" ):
                return visitor.visitBlock(self)
            else:
                return visitor.visitChildren(self)




    def block(self):

        localctx = PipingLanguageParser.BlockContext(self, self._ctx, self.state)
        self.enterRule(localctx, 32, self.RULE_block)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 205
            self.match(PipingLanguageParser.T__11)
            self.state = 209
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while (((_la) & ~0x3f) == 0 and ((1 << _la) & 6442458498) != 0):
                self.state = 206
                self.statement()
                self.state = 211
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 212
            self.match(PipingLanguageParser.T__12)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ExpressionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def pipeExpression(self):
            return self.getTypedRuleContext(PipingLanguageParser.PipeExpressionContext,0)


        def getRuleIndex(self):
            return PipingLanguageParser.RULE_expression

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterExpression" ):
                listener.enterExpression(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitExpression" ):
                listener.exitExpression(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitExpression" ):
                return visitor.visitExpression(self)
            else:
                return visitor.visitChildren(self)




    def expression(self):

        localctx = PipingLanguageParser.ExpressionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 34, self.RULE_expression)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 214
            self.pipeExpression(0)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class PipeExpressionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def logicalOrExpression(self):
            return self.getTypedRuleContext(PipingLanguageParser.LogicalOrExpressionContext,0)


        def pipeExpression(self):
            return self.getTypedRuleContext(PipingLanguageParser.PipeExpressionContext,0)


        def functionCall(self):
            return self.getTypedRuleContext(PipingLanguageParser.FunctionCallContext,0)


        def getRuleIndex(self):
            return PipingLanguageParser.RULE_pipeExpression

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterPipeExpression" ):
                listener.enterPipeExpression(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitPipeExpression" ):
                listener.exitPipeExpression(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPipeExpression" ):
                return visitor.visitPipeExpression(self)
            else:
                return visitor.visitChildren(self)



    def pipeExpression(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = PipingLanguageParser.PipeExpressionContext(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 36
        self.enterRecursionRule(localctx, 36, self.RULE_pipeExpression, _p)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 217
            self.logicalOrExpression(0)
            self._ctx.stop = self._input.LT(-1)
            self.state = 224
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,15,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    localctx = PipingLanguageParser.PipeExpressionContext(self, _parentctx, _parentState)
                    self.pushNewRecursionContext(localctx, _startState, self.RULE_pipeExpression)
                    self.state = 219
                    if not self.precpred(self._ctx, 2):
                        from antlr4.error.Errors import FailedPredicateException
                        raise FailedPredicateException(self, "self.precpred(self._ctx, 2)")
                    self.state = 220
                    self.match(PipingLanguageParser.T__13)
                    self.state = 221
                    self.functionCall() 
                self.state = 226
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,15,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
        return localctx


    class LogicalOrExpressionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def logicalAndExpression(self):
            return self.getTypedRuleContext(PipingLanguageParser.LogicalAndExpressionContext,0)


        def logicalOrExpression(self):
            return self.getTypedRuleContext(PipingLanguageParser.LogicalOrExpressionContext,0)


        def getRuleIndex(self):
            return PipingLanguageParser.RULE_logicalOrExpression

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterLogicalOrExpression" ):
                listener.enterLogicalOrExpression(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitLogicalOrExpression" ):
                listener.exitLogicalOrExpression(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitLogicalOrExpression" ):
                return visitor.visitLogicalOrExpression(self)
            else:
                return visitor.visitChildren(self)



    def logicalOrExpression(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = PipingLanguageParser.LogicalOrExpressionContext(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 38
        self.enterRecursionRule(localctx, 38, self.RULE_logicalOrExpression, _p)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 228
            self.logicalAndExpression(0)
            self._ctx.stop = self._input.LT(-1)
            self.state = 235
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,16,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    localctx = PipingLanguageParser.LogicalOrExpressionContext(self, _parentctx, _parentState)
                    self.pushNewRecursionContext(localctx, _startState, self.RULE_logicalOrExpression)
                    self.state = 230
                    if not self.precpred(self._ctx, 2):
                        from antlr4.error.Errors import FailedPredicateException
                        raise FailedPredicateException(self, "self.precpred(self._ctx, 2)")
                    self.state = 231
                    self.match(PipingLanguageParser.T__14)
                    self.state = 232
                    self.logicalAndExpression(0) 
                self.state = 237
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,16,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
        return localctx


    class LogicalAndExpressionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def equalityExpression(self):
            return self.getTypedRuleContext(PipingLanguageParser.EqualityExpressionContext,0)


        def logicalAndExpression(self):
            return self.getTypedRuleContext(PipingLanguageParser.LogicalAndExpressionContext,0)


        def getRuleIndex(self):
            return PipingLanguageParser.RULE_logicalAndExpression

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterLogicalAndExpression" ):
                listener.enterLogicalAndExpression(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitLogicalAndExpression" ):
                listener.exitLogicalAndExpression(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitLogicalAndExpression" ):
                return visitor.visitLogicalAndExpression(self)
            else:
                return visitor.visitChildren(self)



    def logicalAndExpression(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = PipingLanguageParser.LogicalAndExpressionContext(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 40
        self.enterRecursionRule(localctx, 40, self.RULE_logicalAndExpression, _p)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 239
            self.equalityExpression(0)
            self._ctx.stop = self._input.LT(-1)
            self.state = 246
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,17,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    localctx = PipingLanguageParser.LogicalAndExpressionContext(self, _parentctx, _parentState)
                    self.pushNewRecursionContext(localctx, _startState, self.RULE_logicalAndExpression)
                    self.state = 241
                    if not self.precpred(self._ctx, 2):
                        from antlr4.error.Errors import FailedPredicateException
                        raise FailedPredicateException(self, "self.precpred(self._ctx, 2)")
                    self.state = 242
                    self.match(PipingLanguageParser.T__15)
                    self.state = 243
                    self.equalityExpression(0) 
                self.state = 248
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,17,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
        return localctx


    class EqualityExpressionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def relationalExpression(self):
            return self.getTypedRuleContext(PipingLanguageParser.RelationalExpressionContext,0)


        def equalityExpression(self):
            return self.getTypedRuleContext(PipingLanguageParser.EqualityExpressionContext,0)


        def getRuleIndex(self):
            return PipingLanguageParser.RULE_equalityExpression

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterEqualityExpression" ):
                listener.enterEqualityExpression(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitEqualityExpression" ):
                listener.exitEqualityExpression(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitEqualityExpression" ):
                return visitor.visitEqualityExpression(self)
            else:
                return visitor.visitChildren(self)



    def equalityExpression(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = PipingLanguageParser.EqualityExpressionContext(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 42
        self.enterRecursionRule(localctx, 42, self.RULE_equalityExpression, _p)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 250
            self.relationalExpression(0)
            self._ctx.stop = self._input.LT(-1)
            self.state = 260
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,19,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    self.state = 258
                    self._errHandler.sync(self)
                    la_ = self._interp.adaptivePredict(self._input,18,self._ctx)
                    if la_ == 1:
                        localctx = PipingLanguageParser.EqualityExpressionContext(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_equalityExpression)
                        self.state = 252
                        if not self.precpred(self._ctx, 3):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 3)")
                        self.state = 253
                        self.match(PipingLanguageParser.T__16)
                        self.state = 254
                        self.relationalExpression(0)
                        pass

                    elif la_ == 2:
                        localctx = PipingLanguageParser.EqualityExpressionContext(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_equalityExpression)
                        self.state = 255
                        if not self.precpred(self._ctx, 2):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 2)")
                        self.state = 256
                        self.match(PipingLanguageParser.T__17)
                        self.state = 257
                        self.relationalExpression(0)
                        pass

             
                self.state = 262
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,19,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
        return localctx


    class RelationalExpressionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def additiveExpression(self):
            return self.getTypedRuleContext(PipingLanguageParser.AdditiveExpressionContext,0)


        def relationalExpression(self):
            return self.getTypedRuleContext(PipingLanguageParser.RelationalExpressionContext,0)


        def getRuleIndex(self):
            return PipingLanguageParser.RULE_relationalExpression

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterRelationalExpression" ):
                listener.enterRelationalExpression(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitRelationalExpression" ):
                listener.exitRelationalExpression(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitRelationalExpression" ):
                return visitor.visitRelationalExpression(self)
            else:
                return visitor.visitChildren(self)



    def relationalExpression(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = PipingLanguageParser.RelationalExpressionContext(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 44
        self.enterRecursionRule(localctx, 44, self.RULE_relationalExpression, _p)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 264
            self.additiveExpression(0)
            self._ctx.stop = self._input.LT(-1)
            self.state = 280
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,21,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    self.state = 278
                    self._errHandler.sync(self)
                    la_ = self._interp.adaptivePredict(self._input,20,self._ctx)
                    if la_ == 1:
                        localctx = PipingLanguageParser.RelationalExpressionContext(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_relationalExpression)
                        self.state = 266
                        if not self.precpred(self._ctx, 5):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 5)")
                        self.state = 267
                        self.match(PipingLanguageParser.T__18)
                        self.state = 268
                        self.additiveExpression(0)
                        pass

                    elif la_ == 2:
                        localctx = PipingLanguageParser.RelationalExpressionContext(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_relationalExpression)
                        self.state = 269
                        if not self.precpred(self._ctx, 4):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 4)")
                        self.state = 270
                        self.match(PipingLanguageParser.T__19)
                        self.state = 271
                        self.additiveExpression(0)
                        pass

                    elif la_ == 3:
                        localctx = PipingLanguageParser.RelationalExpressionContext(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_relationalExpression)
                        self.state = 272
                        if not self.precpred(self._ctx, 3):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 3)")
                        self.state = 273
                        self.match(PipingLanguageParser.T__20)
                        self.state = 274
                        self.additiveExpression(0)
                        pass

                    elif la_ == 4:
                        localctx = PipingLanguageParser.RelationalExpressionContext(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_relationalExpression)
                        self.state = 275
                        if not self.precpred(self._ctx, 2):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 2)")
                        self.state = 276
                        self.match(PipingLanguageParser.T__21)
                        self.state = 277
                        self.additiveExpression(0)
                        pass

             
                self.state = 282
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,21,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
        return localctx


    class AdditiveExpressionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def multiplicativeExpression(self):
            return self.getTypedRuleContext(PipingLanguageParser.MultiplicativeExpressionContext,0)


        def additiveExpression(self):
            return self.getTypedRuleContext(PipingLanguageParser.AdditiveExpressionContext,0)


        def getRuleIndex(self):
            return PipingLanguageParser.RULE_additiveExpression

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterAdditiveExpression" ):
                listener.enterAdditiveExpression(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitAdditiveExpression" ):
                listener.exitAdditiveExpression(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitAdditiveExpression" ):
                return visitor.visitAdditiveExpression(self)
            else:
                return visitor.visitChildren(self)



    def additiveExpression(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = PipingLanguageParser.AdditiveExpressionContext(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 46
        self.enterRecursionRule(localctx, 46, self.RULE_additiveExpression, _p)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 284
            self.multiplicativeExpression(0)
            self._ctx.stop = self._input.LT(-1)
            self.state = 294
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,23,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    self.state = 292
                    self._errHandler.sync(self)
                    la_ = self._interp.adaptivePredict(self._input,22,self._ctx)
                    if la_ == 1:
                        localctx = PipingLanguageParser.AdditiveExpressionContext(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_additiveExpression)
                        self.state = 286
                        if not self.precpred(self._ctx, 3):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 3)")
                        self.state = 287
                        self.match(PipingLanguageParser.T__22)
                        self.state = 288
                        self.multiplicativeExpression(0)
                        pass

                    elif la_ == 2:
                        localctx = PipingLanguageParser.AdditiveExpressionContext(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_additiveExpression)
                        self.state = 289
                        if not self.precpred(self._ctx, 2):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 2)")
                        self.state = 290
                        self.match(PipingLanguageParser.T__23)
                        self.state = 291
                        self.multiplicativeExpression(0)
                        pass

             
                self.state = 296
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,23,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
        return localctx


    class MultiplicativeExpressionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def unaryExpression(self):
            return self.getTypedRuleContext(PipingLanguageParser.UnaryExpressionContext,0)


        def multiplicativeExpression(self):
            return self.getTypedRuleContext(PipingLanguageParser.MultiplicativeExpressionContext,0)


        def getRuleIndex(self):
            return PipingLanguageParser.RULE_multiplicativeExpression

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterMultiplicativeExpression" ):
                listener.enterMultiplicativeExpression(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitMultiplicativeExpression" ):
                listener.exitMultiplicativeExpression(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitMultiplicativeExpression" ):
                return visitor.visitMultiplicativeExpression(self)
            else:
                return visitor.visitChildren(self)



    def multiplicativeExpression(self, _p:int=0):
        _parentctx = self._ctx
        _parentState = self.state
        localctx = PipingLanguageParser.MultiplicativeExpressionContext(self, self._ctx, _parentState)
        _prevctx = localctx
        _startState = 48
        self.enterRecursionRule(localctx, 48, self.RULE_multiplicativeExpression, _p)
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 298
            self.unaryExpression()
            self._ctx.stop = self._input.LT(-1)
            self.state = 308
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,25,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    if self._parseListeners is not None:
                        self.triggerExitRuleEvent()
                    _prevctx = localctx
                    self.state = 306
                    self._errHandler.sync(self)
                    la_ = self._interp.adaptivePredict(self._input,24,self._ctx)
                    if la_ == 1:
                        localctx = PipingLanguageParser.MultiplicativeExpressionContext(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_multiplicativeExpression)
                        self.state = 300
                        if not self.precpred(self._ctx, 3):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 3)")
                        self.state = 301
                        self.match(PipingLanguageParser.T__24)
                        self.state = 302
                        self.unaryExpression()
                        pass

                    elif la_ == 2:
                        localctx = PipingLanguageParser.MultiplicativeExpressionContext(self, _parentctx, _parentState)
                        self.pushNewRecursionContext(localctx, _startState, self.RULE_multiplicativeExpression)
                        self.state = 303
                        if not self.precpred(self._ctx, 2):
                            from antlr4.error.Errors import FailedPredicateException
                            raise FailedPredicateException(self, "self.precpred(self._ctx, 2)")
                        self.state = 304
                        self.match(PipingLanguageParser.T__25)
                        self.state = 305
                        self.unaryExpression()
                        pass

             
                self.state = 310
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,25,self._ctx)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.unrollRecursionContexts(_parentctx)
        return localctx


    class UnaryExpressionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def unaryExpression(self):
            return self.getTypedRuleContext(PipingLanguageParser.UnaryExpressionContext,0)


        def primaryExpression(self):
            return self.getTypedRuleContext(PipingLanguageParser.PrimaryExpressionContext,0)


        def getRuleIndex(self):
            return PipingLanguageParser.RULE_unaryExpression

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterUnaryExpression" ):
                listener.enterUnaryExpression(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitUnaryExpression" ):
                listener.exitUnaryExpression(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitUnaryExpression" ):
                return visitor.visitUnaryExpression(self)
            else:
                return visitor.visitChildren(self)




    def unaryExpression(self):

        localctx = PipingLanguageParser.UnaryExpressionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 50, self.RULE_unaryExpression)
        try:
            self.state = 316
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [27]:
                self.enterOuterAlt(localctx, 1)
                self.state = 311
                self.match(PipingLanguageParser.T__26)
                self.state = 312
                self.unaryExpression()
                pass
            elif token in [24]:
                self.enterOuterAlt(localctx, 2)
                self.state = 313
                self.match(PipingLanguageParser.T__23)
                self.state = 314
                self.unaryExpression()
                pass
            elif token in [4, 28, 29, 30, 31, 32]:
                self.enterOuterAlt(localctx, 3)
                self.state = 315
                self.primaryExpression()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class PrimaryExpressionContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expression(self):
            return self.getTypedRuleContext(PipingLanguageParser.ExpressionContext,0)


        def functionCall(self):
            return self.getTypedRuleContext(PipingLanguageParser.FunctionCallContext,0)


        def NUMBER(self):
            return self.getToken(PipingLanguageParser.NUMBER, 0)

        def STRING(self):
            return self.getToken(PipingLanguageParser.STRING, 0)

        def BOOLEAN(self):
            return self.getToken(PipingLanguageParser.BOOLEAN, 0)

        def ID(self):
            return self.getToken(PipingLanguageParser.ID, 0)

        def getRuleIndex(self):
            return PipingLanguageParser.RULE_primaryExpression

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterPrimaryExpression" ):
                listener.enterPrimaryExpression(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitPrimaryExpression" ):
                listener.exitPrimaryExpression(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPrimaryExpression" ):
                return visitor.visitPrimaryExpression(self)
            else:
                return visitor.visitChildren(self)




    def primaryExpression(self):

        localctx = PipingLanguageParser.PrimaryExpressionContext(self, self._ctx, self.state)
        self.enterRule(localctx, 52, self.RULE_primaryExpression)
        try:
            self.state = 327
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [4]:
                self.enterOuterAlt(localctx, 1)
                self.state = 318
                self.match(PipingLanguageParser.T__3)
                self.state = 319
                self.expression()
                self.state = 320
                self.match(PipingLanguageParser.T__5)
                pass
            elif token in [31]:
                self.enterOuterAlt(localctx, 2)
                self.state = 322
                self.functionCall()
                pass
            elif token in [29]:
                self.enterOuterAlt(localctx, 3)
                self.state = 323
                self.match(PipingLanguageParser.NUMBER)
                pass
            elif token in [30]:
                self.enterOuterAlt(localctx, 4)
                self.state = 324
                self.match(PipingLanguageParser.STRING)
                pass
            elif token in [28]:
                self.enterOuterAlt(localctx, 5)
                self.state = 325
                self.match(PipingLanguageParser.BOOLEAN)
                pass
            elif token in [32]:
                self.enterOuterAlt(localctx, 6)
                self.state = 326
                self.match(PipingLanguageParser.ID)
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx



    def sempred(self, localctx:RuleContext, ruleIndex:int, predIndex:int):
        if self._predicates == None:
            self._predicates = dict()
        self._predicates[18] = self.pipeExpression_sempred
        self._predicates[19] = self.logicalOrExpression_sempred
        self._predicates[20] = self.logicalAndExpression_sempred
        self._predicates[21] = self.equalityExpression_sempred
        self._predicates[22] = self.relationalExpression_sempred
        self._predicates[23] = self.additiveExpression_sempred
        self._predicates[24] = self.multiplicativeExpression_sempred
        pred = self._predicates.get(ruleIndex, None)
        if pred is None:
            raise Exception("No predicate with index:" + str(ruleIndex))
        else:
            return pred(localctx, predIndex)

    def pipeExpression_sempred(self, localctx:PipeExpressionContext, predIndex:int):
            if predIndex == 0:
                return self.precpred(self._ctx, 2)
         

    def logicalOrExpression_sempred(self, localctx:LogicalOrExpressionContext, predIndex:int):
            if predIndex == 1:
                return self.precpred(self._ctx, 2)
         

    def logicalAndExpression_sempred(self, localctx:LogicalAndExpressionContext, predIndex:int):
            if predIndex == 2:
                return self.precpred(self._ctx, 2)
         

    def equalityExpression_sempred(self, localctx:EqualityExpressionContext, predIndex:int):
            if predIndex == 3:
                return self.precpred(self._ctx, 3)
         

            if predIndex == 4:
                return self.precpred(self._ctx, 2)
         

    def relationalExpression_sempred(self, localctx:RelationalExpressionContext, predIndex:int):
            if predIndex == 5:
                return self.precpred(self._ctx, 5)
         

            if predIndex == 6:
                return self.precpred(self._ctx, 4)
         

            if predIndex == 7:
                return self.precpred(self._ctx, 3)
         

            if predIndex == 8:
                return self.precpred(self._ctx, 2)
         

    def additiveExpression_sempred(self, localctx:AdditiveExpressionContext, predIndex:int):
            if predIndex == 9:
                return self.precpred(self._ctx, 3)
         

            if predIndex == 10:
                return self.precpred(self._ctx, 2)
         

    def multiplicativeExpression_sempred(self, localctx:MultiplicativeExpressionContext, predIndex:int):
            if predIndex == 11:
                return self.precpred(self._ctx, 3)
         

            if predIndex == 12:
                return self.precpred(self._ctx, 2)
         




