import sys
from lexer import Lexer
from parser import Parser
from interpreter import Interpreter


def run(code):
    lexer = Lexer(code)
    parser = Parser(lexer)
    ast = parser.parse()

    interpreter = Interpreter()
    interpreter.visit(ast)


if __name__ == "__main__":
    
    if len(sys.argv) < 2:
        print("Usage: python main.py filename.raw")
        sys.exit()

    filename = sys.argv[1]

    with open(filename, "r") as f:
        code = f.read()

    run(code)