# interpreter.py

from ast_nodes import (
    Program, Assign, Out,If,
    BinOp, Number, String, Var, In, ReturnNode,ForNode
)

class Interpreter:
    def __init__(self):
        self.symbols = {}
        self.functions = {}

    def visit(self, node):
        method_name = f"visit_{type(node).__name__}"
        method = getattr(self, method_name, self.no_visit_method)
        return method(node)

    def no_visit_method(self, node):
        raise Exception(f"No visit method for {type(node).__name__}")

   
    def visit_Program(self, node):
        for statement in node.statements:
            self.visit(statement)

    def visit_If(self, node):
        condition_value = self.visit(node.condition)

        if condition_value:
            for stmt in node.true_block:
                self.visit(stmt)
        elif node.false_block:
            for stmt in node.false_block:
                self.visit(stmt)
    
    def visit_Assign(self, node):
        value = self.visit(node.value)
        self.symbols[node.name] = value

    
    def visit_Out(self, node):
        value = self.visit(node.expr)
        print(value)

    
    def visit_BinOp(self, node):
        left = self.visit(node.left)
        right = self.visit(node.right)

        if node.op == "PLUS":
            return left + right
        if node.op == "MINUS":
            return left - right
        if node.op == "MUL":
            return left * right
        if node.op == "DIV":
            return left / right

        if node.op == "GT":
            return left > right
        if node.op == "LT":
            return left < right
        if node.op == "EQ":
            return left == right
        if node.op == "NE":
            return left != right

        raise Exception(f"Unknown operator {node.op}")

    
    def visit_Number(self, node):
        return node.value

    def visit_String(self, node):
        return node.value

   
    def visit_Var(self, node):
        if node.name not in self.symbols:
            raise Exception(f"Runtime error: '{node.name}' is not defined")
        return self.symbols[node.name]

  
    def visit_In(self, node):
        value = input()
        try:
            return int(value)
        except ValueError:
            return value
        
    def visit_WhileNode(self, node):
        while self.visit(node.condition):
            for statement in node.body:
                self.visit(statement)

    def visit_FuncDef(self, node):
        self.functions[node.name] = node
    def visit_FuncCall(self, node):
        func = self.functions.get(node.name)

        if not func:
            raise Exception(f"Function '{node.name}' not defined")

        local_scope = {}

        for i in range(len(func.params)):
            local_scope[func.params[i]] = self.visit(node.args[i])

        old_symbols = self.symbols
        self.symbols = {**old_symbols, **local_scope}

        result = None

        for stmt in func.body:
            if isinstance(stmt, ReturnNode):
                result = self.visit(stmt.value)
                break
            self.visit(stmt)

        self.symbols = old_symbols
        return result
    
    def visit_ReturnNode(self, node):
        return self.visit(node.value)
    
    def visit_ForNode(self, node):
        start = self.visit(node.start)
        end = self.visit(node.end)

        for i in range(start, end):
            self.symbols[node.var_name] = i

            for stmt in node.body:
                self.visit(stmt)