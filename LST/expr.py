class Func: pass
class Expr: pass
class Term: pass

NOT: str = '~'

class Func:
    def __init__(self, funcStr: str) -> None:
        self.exprs: list[Expr] = []
        self.funcStr: str = funcStr
        self.parseStr()
    
    # def parseStr(self) -> None:
    #     index: int = 0
    #     while index < len(self.funcStr):
    #         expr, index = self.getExpr(index)
    #         self.exprs.append(expr)

    # def getExpr(self, index) -> tuple[Expr, int]:
    #     exprStr: str = ""
    #     if index == '(':
    #         expr, index = self.getExpr(index)
    #         return (expr, index)
    #     elif index == ')':
    #         return (Expr(exprStr), index+1)
    #     else:
    #         while 
    #         exprStr += self.funcStr[index]
    
    def parseStr(self) -> None:
        exprStr: str = ''
        for i, s in enumerate(self.funcStr):
            if s == '(':
                exprStr = ''
            elif s == ')':
                self.exprs.append(Expr(exprStr))
                exprStr = ''
            else:
                exprStr += s

        if exprStr:
            self.exprs.append(Expr(exprStr))

    def __repr__(self) -> str:
        return ''.join(map(str, self.exprs))

class Expr:
    def __init__(self, expr: str | list[Term]) -> None:
        self.terms: list[Term] = []
        if isinstance(expr, str):
            self.parseStr(expr)
        elif isinstance(expr, list):
            self.terms = expr[:]
        
        self.isZero: bool = False if self.terms else True

    def parseStr(self, exprStr: str) -> None:
        self.terms = [Term(i.strip()) for i in exprStr.split('+')]
    
    def removeDup(self) -> None:
        pass
    
    def __mul__(self, other: Expr | Term) -> Expr:
        if isinstance(other, Term):
            return other*self
        elif isinstance(other, Expr):
            terms: list[Term] = []
            for i in self.terms:
                for j in other.terms:
                    terms.append(i*j)
            expr = Expr(terms)
            expr.removeDup()
            return 
    
    def __repr__(self) -> str:
        return f"({' + '.join(map(str, self.terms))})"

    __str__ = __repr__

class Term:
    def __init__(self, exprStr: str = '') -> None:
        self.vars: list[str] = []
        self.parseStr(exprStr)
        self.isZero: bool = False
    
    def parseStr(self, exprStr: str) -> None:
        self.vars = []
        for v in exprStr:
            if not v or v == '*':
                continue
            elif len(self.vars) and self.vars[-1] == "~":
                self.vars[-1] += v
            else:
                self.vars.append(v)
    
    def varInTerm(self, var: str) -> int:
        if var in self.vars:
            return 1
        for i, v in enumerate(self.vars):
            if v[-1] == var[-1]:
                self.isZero = True
                return -(i+1)
        return 0

    def addVars(self, *args: tuple[str]) -> None:
        for i in args:
            s: int = self.varInTerm(i)
            if s > 0:
                continue
            elif s == 0:
                self.vars.append(i)
            else:
                self.vars.pop(-s-1)
    
    def __mul__(self, other: Term | Expr) -> Term | Expr:
        if isinstance(other, Term):
            term: Term = Term()
            term.addVars(*self.vars, *other.vars)
            return term
        elif isinstance(other, Expr):
            terms: list[Term] = []
            for i in other.terms:
                terms.append(self*i)
            return Expr(terms)
        else:
            return NotImplemented
    
    def __repr__(self):
        return ''.join(self.vars)

    __str__ = __repr__

if __name__ == '__main__':
    f: Func = Func("x + yz")
    t1: Term = Term("xy")
    t2: Term = Term("~yz")
    e: Expr = Expr("x + y  + z")
    print(t1*e)