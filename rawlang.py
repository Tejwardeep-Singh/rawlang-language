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


def run_file(filename):
    try:
        with open(filename, "r") as f:
            code = f.read()
        run(code)
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found")


def repl():
    print("RawLang REPL (type 'exit' to quit)")
    interpreter = Interpreter()

    while True:
        try:
            code = input(">>> ")
            if code.strip() == "exit":
                break

            lexer = Lexer(code)
            parser = Parser(lexer)
            ast = parser.parse()

            interpreter.visit(ast)

        except Exception as e:
            print("Error:", e)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        run_file(sys.argv[1])
    else:
        repl()  