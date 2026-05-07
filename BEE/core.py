from typing import Self
from matrix import SquareMatrix
class Variable: pass
class Equation: pass
class Loop: pass
class Expr: pass

class EqSystem:
    def __init__(self, varNames: list[str]) -> None:
        self.varNames = varNames
        self.equations: list[list[int | float]] = []

    def addEq(self, expr: Expr) -> None:
        eq: list[int | float] = []
        for i in self.varNames:
            idx: int = expr.hasVar(i)
            if idx >= 0:
                eq.append(expr.terms[idx].value)
            else:
                eq.append(0)
        self.equations.append(eq)
    
    def solve(self) -> list[int | float]:
        constants = [-i[-1] for i in self.equations]
        m1 = SquareMatrix([[i[j] for j in range(len(i) - 1)] for i in self.equations])
        m2 = m1.changeCol(0, constants)
        m3 = m1.changeCol(1, constants)
        m4 = m1.changeCol(2, constants)
        d1 = m1.det()
        return [m2.det() / d1, m3.det() / d1, m4.det() / d1]

class Expr:
    def __init__(self, varNames: set[str] | list[str], terms: list[Variable] = None) -> None:
        self.terms: list[Variable] = [] if terms is None else terms
        self.varNames: set[str] = set(varNames)
        self.varsLen: int = len(varNames)
    
    def simplify(self) -> Self:
        terms: list[Variable] = []
        for i in self.terms:
            for j in range(len(terms)):
                if i.name == terms[j].name:
                    terms[j] += i
                    break
            else:
                terms.append(i)
        self.terms = terms
        return self

    def hasVar(self, name) -> int:
        for i, t in enumerate(self.terms):
            if t.name == name:
                return i
        return -1
    
    def __add__(self, other: Variable | Expr) -> Expr:
        if isinstance(other, Variable):
            expr = Expr(self.varNames | {other.name}, self.terms + [other])
        elif isinstance(other, Expr):
            expr = Expr(self.varNames | other.varNames, self.terms + other.terms)
        else:
            return NotImplemented
        return expr

    def __mul__(self, other: Variable | Expr | int | float) -> Expr:
        if isinstance(other, Variable):
            expr: Expr = Expr(self.varNames | {other.name}, [other * t for t in self.terms])
        elif isinstance(other, int | float):
            expr: Expr = Expr(self.varNames, [other * i for i in self.terms])
        else:
            return NotImplemented
        return expr

    def __div__(self, other: Variable | Expr | int | float) -> Expr:
        if isinstance(other, Variable):
            expr: Expr = Expr(self.varNames | {other.name}, {other})
        elif isinstance(other, int | float):
            expr: Expr = Expr(self.varNames, [i / other for i in self.terms])
        else:
            return NotImplemented
        return expr
    
    def __neg__(self) -> Expr:
        return Expr(self.varNames, [-v for v in self.terms])

    def __repr__(self) -> str:
        return ' + '.join(str(t) for t in self.terms)

class Variable:
    def __init__(self, value: int | float, name: str = '') -> None:
        self.value: int | float = value
        self.name: str = name
    
    def __add__(self, other: Variable) -> Variable:
        if isinstance(other, Variable):
            if self.name == other.name:
                return Variable(self.value + other.value, self.name)
            elif self.name != other.name:
                return Expr([self.name, other.name], [self, other])
        elif isinstance(other, Expr):
            return other.__add__(self)
        return NotImplemented
    
    def __sub__(self, other: Variable) -> Variable:
        if isinstance(other, Variable):
            if self.name == other.name:
                return Variable(self.value - other.value, self.name)
            elif self.name != other.name:
                return Expr([self.name, other.name], [self, -other])
        elif isinstance(other, Expr):
            return (-other).__add__(self)
        return NotImplemented
    
    def __mul__(self, other: Variable | int | float) -> Variable:
        if isinstance(other, Variable):
            return Variable(self.value * other.value, self.name + other.name)
        elif isinstance(other, int | float):
            return Variable(self.value * other, self.name)
        elif isinstance(other, Expr):
            return other.__mul__(self)
        else:
            return NotImplemented
    
    __rmul__ = __mul__
    __radd__ = __add__
        
    def __div__(self, other: Variable) -> Variable:
        if isinstance(other, Variable):
            return Variable(self.value / other.value, f"({self.name}/{other.name})")
        elif isinstance(other, int | float):
            return Variable(self.value / other, self.name)
        elif isinstance(other, Expr):
            return other.__div__(self)
        else:
            return NotImplemented
    
    def __neg__(self) -> Variable:
        return Variable(-self.value, self.name)

    def __repr__(self) -> str:
        return f"({self.value}){self.name}"

class Component:
    def __init__(self, value: Variable, _type: str) -> None:
        self.value: Variable = value
        self.type: str = _type
    
class Resistor(Component):
    def __init__(self, value: int | float) -> None:
        super().__init__(Variable(value), "RESISTOR")
    
    def getVolt(self, current: Variable | Expr) -> Variable | Expr:
        return -(current * self.value)

class VoltageSrc(Component):
    def __init__(self, value: int | float, dir: int) -> None:
        super().__init__(Variable(value), "VOLTAGESRC")
        self.dir: int = dir #1(+ -), -1(- +)
    
    def getVolt(self, *args) -> Variable:
        return self.dir * self.value

class Loop:
    def __init__(self, _id: int) -> None:
        self.components: list[list[Component]] = [[] for i in range(4)]
        self._id: int = _id
        self.current: Variable = Variable(1, f"I{_id}")
        self.neightbours: list[Loop] = [None for i in range(4)]
    
    def addNeightboor(self, loop: Loop, dir: int) -> None:
        self.neightbours[dir] = loop
    
    def extend(self, dir: int, _id: int) -> Loop:
        loop: Loop = Loop(_id)
        self.addNeightboor(loop, dir)
        loop.components[(dir+2) % 4] = self.components[dir]
        loop.addNeightboor(self, (dir+2)%4)
        return loop

    def addComponent(self, comp: Component, dir: int) -> None:
        self.components[dir].append(comp)
    
    def applyKVL(self) -> Equation:
        equation: Expr = Expr([self.current.name] + [i.current.name for i in self.neightbours if i is not None])
        for dir, l in enumerate(self.components):
            current = self.current if self.neightbours[dir] is None else (self.current - self.neightbours[dir].current)
            for idx, comp in enumerate(l):
                equation += comp.getVolt(current)
        return equation.simplify()

if __name__ == "__main__":
    loop1: Loop = Loop(1)
    loop1.addComponent(VoltageSrc(100, 1), 0)
    loop1.addComponent(Resistor(5), 0)
    loop1.addComponent(Resistor(4), 2)
    
    loop2: Loop = loop1.extend(2, 2)
    loop2.addComponent(Resistor(6), 1)
    loop2.addComponent(Resistor(10), 2)

    loop3: Loop = loop2.extend(2, 3)
    loop3.addComponent(Resistor(3), 2)
    loop3.addComponent(VoltageSrc(50, -1), 2)

    eq1: Expr = loop1.applyKVL()
    eq2: Expr = loop2.applyKVL()
    eq3: Expr = loop3.applyKVL()

    system: EqSystem = EqSystem(["I1", "I2", "I3", ""])
    system.addEq(eq1)
    system.addEq(eq2)
    system.addEq(eq3)

    print(eq1)
    print(eq2)
    print(eq3)
    print(system.solve())