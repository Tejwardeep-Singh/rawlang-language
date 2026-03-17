# ast_nodes.py

class AST:
    pass


class Program(AST):
    def __init__(self, statements):
        self.statements = statements


class Assign(AST):
    def __init__(self, name, value):
        self.name = name
        self.value = value


class Out(AST):
    def __init__(self, expr):
        self.expr = expr


class BinOp(AST):
    def __init__(self, left, op, right):
        self.left = left
        self.op = op
        self.right = right


class Number(AST):
    def __init__(self, value):
        self.value = value


class String(AST):
    def __init__(self, value):
        self.value = value


class Var(AST):
    def __init__(self, name):
        self.name = name


class In(AST):
    def __init__(self):
        pass
    
class If(AST):
    def __init__(self, condition, true_block, false_block=None):
        self.condition = condition
        self.true_block = true_block
        self.false_block = false_block
class WhileNode:
    def __init__(self, condition, body):
        self.condition = condition
        self.body = body
class FuncDef:
    def __init__(self, name, params, body):
        self.name = name
        self.params = params
        self.body = body


class FuncCall:
    def __init__(self, name, args):
        self.name = name
        self.args = args

class ReturnNode:
    def __init__(self, value):
        self.value = value

class ForNode:
    def __init__(self, var_name, start, end, body):
        self.var_name = var_name
        self.start = start
        self.end = end
        self.body = body