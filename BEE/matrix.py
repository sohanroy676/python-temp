class Matrix:...
class SquareMatrix:...

class Matrix:
    def __init__(self, *args) -> None:
        if len(args) > 1 and isinstance(args[0], int) and isinstance(args[1], int):
            self.rows, self.cols = args[0], args[1]
            self.mat = [[0 for j in range(self.cols)] for i in range(self.rows)]

        elif isinstance(args[0], list):
            self.mat: list[list[float|int]] = args[0]
            self.rows: int = len(self.mat)
            self.cols: int = len(self.mat[0])

        else: raise ValueError(f"Arguments must be of type (list[list[float | int]],) or (int, int)")
        self.cls = Matrix

    def getSubEx(self, r: int, c: int) -> Matrix | SquareMatrix:
        m = []
        for i, row in enumerate(self.mat):
            if i == r: continue
            m.append([])
            for j, e in enumerate(row):
                if j == c: continue
                m[-1].append(e)
        return self.cls(m)
    
    def getMinor(self, r: int, c: int) -> float | int:
        return self.getSubEx(r, c).det()
    
    def transpose(self) -> Matrix | SquareMatrix:
        return self.cls([[self.mat[j][i] for j in range(self.cols)] for i in range(self.rows)])
    
    def copy(self) -> Matrix | SquareMatrix:
        return self.cls(self.asList())
    
    def asList(self) -> list[list[float | int]]:
        return [[j for j in i] for i in self.mat]

    def __add__(self, other: Matrix) -> Matrix | SquareMatrix:
        if not (isinstance(other, Matrix) and self.rows == other.rows and self.cols == other.cols): return NotImplemented
        return self.cls([[self.mat[i][j] + other.mat[i][j] for j in range(self.cols)] for i in range(self.rows)])
    
    def __sub__(self, other: Matrix) -> Matrix | SquareMatrix:
        if not (isinstance(other, Matrix) and self.rows == other.rows and self.cols == other.cols): return NotImplemented
        return self.cls([[self.mat[i][j] - other.mat[i][j] for j in range(self.cols)] for i in range(self.rows)])

    def __mul__(self, other: Matrix | int | float) -> Matrix | SquareMatrix:
        if isinstance(other, Matrix):
            if (self.cols != other.rows): return NotImplemented
            row: int = self.rows
            col: int = other.cols
            res = [[0 for i in range(col)] for j in range(row)]
            for i in range(row):
                for j in range(col):
                    for r in range(self.cols):
                        res[i][j] += self.mat[i][r] * other.mat[r][j]
            return self.cls(res)
        
        elif isinstance(other, int|float):
            return self.cls([[j*other for j in i] for i in self.mat])
        
        else: return NotImplemented
    
    __rmul__ = __mul__

    def __truediv__(self, other: int|float) -> Matrix | SquareMatrix:
        if not isinstance(other, int|float): return NotImplemented
        elif other == 0: raise ZeroDivisionError
        return self.cls([[j/other for j in i] for i in self.mat])

    def __repr__(self) -> str:
        r = ""
        for i in self.mat:
            r += '|'
            r += str(i) + '|\n'
        return r

class SquareMatrix(Matrix):
    def __init__(self, arg: int | list[list[float | int]]):
        if isinstance(arg, int): super().__init__(arg, arg)
        elif isinstance(arg, list): super().__init__(arg)
        else: raise ValueError("arg must be of type int or list[list[float | int]]")
        if(self.rows != self.cols): raise ValueError("rows and cols must be equal in Square Matrix")
        self.cls = SquareMatrix
        self.order: int = self.rows

    def det(self) -> float|int:
        if self.order == 1: return self.mat[0][0]
        elif self.order == 2: return self.mat[0][0] * self.mat[1][1] - self.mat[0][1] * self.mat[1][0]
        d: float|int = 0
        a: float|int = 0
        for i in range(self.rows):
            a = self.mat[i][0] * self.getMinor(i, 0)
            d += a if not i%2 else -a
        return d
    
    def changeCol(self, colIdx: int, newCol: list[int | float]):
        m = SquareMatrix([[j for j in i] for i in self.mat])
        for i in range(m.order):
            m.mat[i][colIdx] = newCol[i]
        return m

    def rank(self) -> int:
        eMat = self.copy()
        m = eMat.mat
        for col in range(self.order-1):
            for row in range(col+1, self.order):
                if m[row][col] == 0: continue
                a, b = m[col][col], m[row][col]
                for c in range(col, self.order): m[row][c] = b*m[col][col] - a*m[row][c]
        r = 0
        for i in m:
            if set(i) != {0}: r += 1
        
        return r
    
    def cofactorMatrix(self) -> SquareMatrix:
        return self.cls([[pow(-1, i+j)*self.getMinor(i, j) for j in range(self.order)] for i in range(self.order)])
    
    def adjoint(self) -> SquareMatrix:
        return self.cofactorMatrix().transpose()

    def copy(self) -> SquareMatrix:
        return self.cls(self.asList())
    
    def isSingular(self) -> bool: return bool(self.det)
    
    def inverse(self) -> SquareMatrix:
        d = self.det()
        if d == 0: raise ValueError("A singular matrix (det = 0) does not have inverse")
        return self.adjoint() / d

    @staticmethod
    def unitMatrix(order:int) -> SquareMatrix:
        return SquareMatrix([[1 if (i == j) else 0 for j in range(order)] for i in range(order)])

# m = SquareMatrix([[1, 2, 3], \
#                   [1, 2, 3], \
#                   [1, 2, 3]])

# n = SquareMatrix([[1, 2, 3], \
#                   [1, 2, 3], \
#                   [1, 2, 3]])

# def main() -> None:
#     for i in range(64):
#         print(f"{67+i}: {(i%31)+1}")

# if __name__ == "__main__":
#     # print(m*n)
#     main()