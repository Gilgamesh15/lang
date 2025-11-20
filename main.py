import sys
from antlr4 import FileStream, CommonTokenStream
from interpreter.PipingLanguageInterpreter import PipingLanguageInterpreter
from lang.PipingLanguageLexer import PipingLanguageLexer
from lang.PipingLanguageParser import PipingLanguageParser

def main(argv=None):
    source_file = sys.argv[1] if argv is None else argv[1]  
    if source_file is None or not source_file.endswith('.plang'):
        print("Please provide a source file.")
        return
    
    input_stream = FileStream(source_file)
    lexer = PipingLanguageLexer(input_stream)
    tokens = CommonTokenStream(lexer)
    parser = PipingLanguageParser(tokens)
    tree = parser.program() 
    interpreter = PipingLanguageInterpreter()
    interpreter.visit(tree)

if __name__ == '__main__':
    main()