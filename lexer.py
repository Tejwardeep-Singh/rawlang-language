
# ---------- Token Types ----------
IDENTIFIER = "IDENTIFIER"
NUMBER     = "NUMBER"
STRING     = "STRING"

ASSIGN = "ASSIGN"
PLUS   = "PLUS"
MINUS  = "MINUS"
MUL    = "MUL"
DIV    = "DIV"

LPAREN = "LPAREN"
RPAREN = "RPAREN"
LBRACE = "LBRACE"
RBRACE = "RBRACE"

# Keywords
IF   = "IF"
ELSE = "ELSE"
OUT  = "OUT"
IN   = "IN"
WHILE = "WHILE"
FUNC = "FUNC"
RETURN = "RETURN"
COMMA = "COMMA"
FOR = "FOR"
TO = "TO"

# Comparison operators
GT = "GT"   
LT = "LT"   
EQ = "EQ"  
NE = "NE"   

EOF = "EOF"


# ---------- Token Class ----------
class Token:
    def __init__(self, type_, value=None):
        self.type = type_
        self.value = value

    def __repr__(self):
        if self.value is not None:
            return f"{self.type}({self.value})"
        return self.type


# ---------- Lexer Class ----------
class Lexer:
    def __init__(self, text):
        self.text = text
        self.pos = 0
        self.current_char = self.text[self.pos] if text else None

    def advance(self):
        """Move to the next character"""
        self.pos += 1
        if self.pos >= len(self.text):
            self.current_char = None
        else:
            self.current_char = self.text[self.pos]

    def peek(self):
        """Look at the next character without consuming it"""
        peek_pos = self.pos + 1
        if peek_pos >= len(self.text):
            return None
        return self.text[peek_pos]

    def skip_whitespace(self):
        """Ignore spaces, tabs, newlines"""
        while self.current_char is not None and self.current_char.isspace():
            self.advance()

    def number(self):
        """Read integer numbers"""
        result = ""
        while self.current_char is not None and self.current_char.isdigit():
            result += self.current_char
            self.advance()
        return Token(NUMBER, int(result))

    def identifier(self):
        """Read identifiers and keywords"""
        result = ""
        while (
            self.current_char is not None
            and (self.current_char.isalnum() or self.current_char == "_")
        ):
            result += self.current_char
            self.advance()

        if result == "out":
            return Token(OUT)
        if result == "in":
            return Token(IN)
        if result == "if":
            return Token(IF)
        if result == "else":
            return Token(ELSE)
        if result == "while":
            return Token(WHILE)
        if result == "func":
            return Token(FUNC)
        if result == "return":
            return Token(RETURN)
        if result == "for":
            return Token(FOR)   
        if result == "to":
            return Token(TO)
        
        return Token(IDENTIFIER, result)

    def string(self):
        """Read strings enclosed in double quotes"""
        self.advance() 
        result = ""

        while self.current_char is not None and self.current_char != '"':
            result += self.current_char
            self.advance()

        if self.current_char != '"':
            raise Exception("Unterminated string literal")

        self.advance() 
        return Token(STRING, result)

    def get_next_token(self):
        """Lexical analyzer (token generator)"""
        while self.current_char is not None:

            if self.current_char.isspace():
                self.skip_whitespace()
                continue

            if self.current_char.isdigit():
                return self.number()

            if self.current_char.isalpha() or self.current_char == "_":
                return self.identifier()

            if self.current_char == '"':
                return self.string()

            
            if self.current_char == "=" and self.peek() == "=":
                self.advance()
                self.advance()
                return Token(EQ)

            if self.current_char == "!" and self.peek() == "=":
                self.advance()
                self.advance()
                return Token(NE)

            if self.current_char == ">":
                self.advance()
                return Token(GT)

            if self.current_char == "<":
                self.advance()
                return Token(LT)

            
            if self.current_char == "=":
                self.advance()
                return Token(ASSIGN)

            
            if self.current_char == "+":
                self.advance()
                return Token(PLUS)

            if self.current_char == "-":
                self.advance()
                return Token(MINUS)

            if self.current_char == "*":
                self.advance()
                return Token(MUL)

            if self.current_char == "/":
                self.advance()
                return Token(DIV)

           
            if self.current_char == "(":
                self.advance()
                return Token(LPAREN)

            if self.current_char == ")":
                self.advance()
                return Token(RPAREN)
            if self.current_char == ",":
                self.advance()
                return Token(COMMA)

            if self.current_char == "{":
                self.advance()
                return Token(LBRACE)

            if self.current_char == "}":
                self.advance()
                return Token(RBRACE)
            
            


            raise Exception(f"Illegal character: '{self.current_char}'")

        return Token(EOF)
