

from lexer import (
    IDENTIFIER, NUMBER, STRING,
    ASSIGN, PLUS, MINUS, MUL, DIV,
    LPAREN, RPAREN, LBRACE, RBRACE,
    OUT, IN, IF, ELSE,
    GT, LT, EQ, NE,
    EOF,WHILE,FUNC, RETURN,COMMA,FOR, TO
)

from ast_nodes import *


class Parser:
    def __init__(self, lexer):
        self.lexer = lexer
        self.current_token = self.lexer.get_next_token()

    def eat(self, token_type):
        if self.current_token.type == token_type:
            self.current_token = self.lexer.get_next_token()
        else:
            raise Exception(
                f"Syntax error: expected {token_type}, got {self.current_token.type}"
            )

   
    def parse(self):
        statements = []
        while self.current_token.type != EOF:
            statements.append(self.statement())
        return Program(statements)

    
    def statement(self):

        if self.current_token.type == WHILE:
            return self.while_statement()
        if self.current_token.type == FUNC:
            return self.func_def()

        if self.current_token.type == RETURN:
            return self.return_stmt()

        if self.current_token.type == IF:
            return self.if_stmt()

        if self.current_token.type == OUT:
            return self.out_stmt()

        if self.current_token.type == IDENTIFIER:
            return self.assignment()
        if self.current_token.type == FOR:
            return self.for_statement()

        raise Exception(f"Invalid statement starting with {self.current_token}")


    def assignment(self):
        var_name = self.current_token.value
        self.eat(IDENTIFIER)
        self.eat(ASSIGN)
        expr = self.expr()
        return Assign(var_name, expr)

    
    def out_stmt(self):
        self.eat(OUT)
        self.eat(LPAREN)
        expr = self.expr()
        self.eat(RPAREN)
        return Out(expr)

 
    def if_stmt(self):
        self.eat(IF)
        condition = self.condition()

        self.eat(LBRACE)
        true_block = []
        while self.current_token.type != RBRACE:
            true_block.append(self.statement())
        self.eat(RBRACE)

        false_block = None
        if self.current_token.type == ELSE:
            self.eat(ELSE)
            self.eat(LBRACE)
            false_block = []
            while self.current_token.type != RBRACE:
                false_block.append(self.statement())
            self.eat(RBRACE)

        return If(condition, true_block, false_block)

  
    def condition(self):
        left = self.expr()

        token = self.current_token
        if token.type in (GT, LT, EQ, NE):
            self.eat(token.type)
            right = self.expr()
            return BinOp(left, token.type, right)

        raise Exception("Invalid condition in IF statement")

    
    def expr(self):
        node = self.term()

        while self.current_token.type in (PLUS, MINUS):
            op = self.current_token.type
            self.eat(op)
            node = BinOp(node, op, self.term())

        return node

    def term(self):
        node = self.factor()

        while self.current_token.type in (MUL, DIV):
            op = self.current_token.type
            self.eat(op)
            node = BinOp(node, op, self.factor())

        return node

    def factor(self):
        token = self.current_token

        if token.type == NUMBER:
            self.eat(NUMBER)
            return Number(token.value)

        if token.type == STRING:
            self.eat(STRING)
            return String(token.value)

        if token.type == IN:
            self.eat(IN)
            return In()

        if token.type == LPAREN:
            self.eat(LPAREN)
            node = self.expr()
            self.eat(RPAREN)
            return node
        
        if token.type == IDENTIFIER:
            name = token.value
            self.eat(IDENTIFIER)

            
            if self.current_token.type == LPAREN:
                self.eat(LPAREN)

                args = []
                if self.current_token.type != RPAREN:
                    args.append(self.expr())

                    while self.current_token.type == COMMA:
                        self.eat(COMMA)
                        args.append(self.expr())

                self.eat(RPAREN)
                return FuncCall(name, args)

            return Var(name)

        raise Exception(f"Unexpected token: {token}")
    
    def while_statement(self):
        self.eat(WHILE)

        condition = self.condition()

        self.eat(LBRACE)

        body = []

        while self.current_token.type != RBRACE:
            body.append(self.statement())

        self.eat(RBRACE)

        return WhileNode(condition, body)
    
    def func_def(self):
        self.eat(FUNC)

        name = self.current_token.value
        self.eat(IDENTIFIER)

        self.eat(LPAREN)

        params = []

        while self.current_token.type != RPAREN:
            
            if self.current_token.type != IDENTIFIER:
                raise Exception(f"Expected parameter name, got {self.current_token.type}")

            params.append(self.current_token.value)
            self.eat(IDENTIFIER)

            if self.current_token.type == COMMA:
                self.eat(COMMA)
            elif self.current_token.type != RPAREN:
                raise Exception("Expected ',' or ')'")

        self.eat(RPAREN)

        self.eat(LBRACE)

        body = []
        while self.current_token.type != RBRACE:
            body.append(self.statement())

        self.eat(RBRACE)

        return FuncDef(name, params, body)
    
    def return_stmt(self):
        self.eat(RETURN)
        value = self.expr()
        return ReturnNode(value)
    
    def for_statement(self):
        self.eat(FOR)

        var_name = self.current_token.value
        self.eat(IDENTIFIER)

        self.eat(ASSIGN)

        start = self.expr()

        self.eat(TO)

        end = self.expr()

        self.eat(LBRACE)

        body = []
        while self.current_token.type != RBRACE:
            body.append(self.statement())

        self.eat(RBRACE)

        return ForNode(var_name, start, end, body)