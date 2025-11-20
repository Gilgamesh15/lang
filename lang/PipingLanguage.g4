grammar PipingLanguage;

program
    : statement+ EOF
    ;

statement
    : 'var' tuplePattern '=' expression ';'
    | 'var' ID '=' expression ';'
    | ID '=' expression ';'
    | ifStatement
    | whileStatement
    | forStatement
    | functionDef
    | returnStatement
    | functionCall ';'
    | block
    ;

tuplePattern
    : '(' ID (',' ID)+ ')'
    ;

functionDef
    : FUNC_ID '(' parameterList? ')' block
    ;

parameterList
    : ID (',' ID)*
    ;

returnStatement
    : 'return' tupleLiteral ';'
    | 'return' expression ';'
    ;

tupleLiteral
    : '(' expression (',' expression)+ ')'
    ;

functionCall
    : FUNC_ID '(' argumentList? ')'
    ;

argumentList
    : expression (',' expression)*
    ;

ifStatement
    : 'if' '(' expression ')' block elseIfStatement* elseStatement?
    ;

elseIfStatement
    : 'else' 'if' '(' expression ')' block
    ;

elseStatement
    : 'else' block
    ;

whileStatement
    : 'while' '(' expression ')' block
    ;

forStatement
    : 'for' '(' forInit ';' expression? ';' forUpdate ')' block
    ;

forInit
    : 'var' ID '=' expression
    |
    ;

forUpdate
    : ID '=' expression
    |
    ;

block
    : '{' statement* '}'
    ;

expression
    : pipeExpression
    ;

pipeExpression
    : pipeExpression '|>' functionCall
    | logicalOrExpression
    ;

logicalOrExpression
    : logicalOrExpression '||' logicalAndExpression
    | logicalAndExpression
    ;

logicalAndExpression
    : logicalAndExpression '&&' equalityExpression
    | equalityExpression
    ;

equalityExpression
    : equalityExpression '==' relationalExpression
    | equalityExpression '!=' relationalExpression
    | relationalExpression
    ;

relationalExpression
    : relationalExpression '<' additiveExpression
    | relationalExpression '>' additiveExpression
    | relationalExpression '<=' additiveExpression
    | relationalExpression '>=' additiveExpression
    | additiveExpression
    ;

additiveExpression
    : additiveExpression '+' multiplicativeExpression
    | additiveExpression '-' multiplicativeExpression
    | multiplicativeExpression
    ;

multiplicativeExpression
    : multiplicativeExpression '*' unaryExpression
    | multiplicativeExpression '/' unaryExpression
    | unaryExpression
    ;

unaryExpression
    : '!' unaryExpression
    | '-' unaryExpression
    | primaryExpression
    ;

primaryExpression
    : '(' expression ')'
    | functionCall
    | NUMBER
    | STRING
    | BOOLEAN
    | ID
    ;

BOOLEAN : 'true' | 'false' ;
NUMBER : [0-9]+ ('.' [0-9]+)? ;
STRING : '"' ~["\\]* '"' ;
FUNC_ID : [A-Z][a-zA-Z_0-9]* ;
ID : [a-z_][a-zA-Z_0-9]* ;
WS : [ \t\r\n]+ -> skip ;
COMMENT : '//' ~[\r\n]* -> skip ;