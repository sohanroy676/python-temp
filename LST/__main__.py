"""
By Sohan Roy Talari
Version - Release 3.1
Logic And Switching Theory
Features : [
    Obtain the Truth Table and minTerms and maxTerms from a Function,
    Obtain the Function from minTerms (improved)
]
"""

#!--------------------------------- Importing the 'core' ----------------------------------------
if __name__ == "__main__":
    import core
else:
    from . import core

# Declaring the Function
Func: core.Function = core.Function()

#~----------------------------- Initializing the function --------------------------------------
def setVariables(vars) -> None:
    '''Sets the variables of the Function'''
    Func.setVariables(vars.split(' '))

def fromMinTerms() -> None:
    '''Gets the Function from minTerms'''
    m = list(map(int, input("MinTerms: ").split()))
    d = list(map(int, input("Dont Cares: ").split()))
    print(' + '.join(Func.fromMinTerms(m, d)[-1][1]))

def fromTable() -> None:
    '''Get the Truth Table, minTerms, maxTerms of the Function'''
    Func.setFunction(input("FUNCTION: "))
    t, minTerms, maxTerms = Func.table()
    vSep = "-" * (4 * Func.varNums + 9)
    print("  Num  | ", str(''.join([f" {i} |" for i in Func.varNames])), " Result")
    for i in t:
        print(vSep)
        print(str(i[0]).center(7), str(''.join([f" {str(j)} |" for j in i[1:-1]])), str(i[-1]).center(7))
    
    print(vSep)
    print(f"MinTerms = {str(minTerms)}")
    print(f"MaxTerms = {str(maxTerms)}")

#!-------------------------------- Main loop --------------------------------------------------
run: bool = True
print("Loaded Successfully")
print("Using LST - Version 3.1")
while run:
    print("Operators: ADD(*), OR(+), COMPLEMENT/INVERSE(~), XOR(^)")
    setVariables(input("USING: "))
    
    mode = int(input("Enter mode [(1)Function, (2)MinTerms]: "))
    
    if mode == 1:
        fromTable()
    elif mode == 2:
        fromMinTerms()
    
    Func.reset()
    run = bool(input("\nContinue?: "))
    print()