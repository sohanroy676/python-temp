class Circuit: pass
class Wire: pass

class Wire:
    def __init__(self) -> None:
        self.input: Circuit = None
        self.output: Circuit = None
        self.state: int = 0
    
    def connect(self, oIdx: int, oCircuit: Circuit, iIdx: int, iCircuit: Circuit) -> None:
        self.output: Circuit = oCircuit
        oCircuit.connect(oIdx, self, "output")
        self.state = oCircuit.outputState
        self.input: Circuit = iCircuit
        iCircuit.connect(iIdx, self, "input")

class Circuit:
    '''Base class for all the Logic Components'''
    def __init__(self, name: str, numInput: int, numOutput: int) -> None:
        self.name: str = name
        self.numInput: int = numInput
        self.inputs: list[Wire] = [[] for i in range(numOutput)]

        self.numOutput: int = numOutput
        self.outputs: list[Wire] = [[] for i in range(numOutput)]

        self.outputState: int = 0
    
    def connect(self, idx: int, wire: Wire, _type: str):
        exec("self.{_type}s[idx].append(wire)")
        # if _type == "output":
        #     self.outputs[idx].append(wire)
        # else:
        #     self.inputs[idx].append(wire)
    
    def tansmit(self):
        for i in self.outputs:
            if not i:
                continue
            i.state = self.outputState
    
    def __repr__(self) -> str:
        return f"{self.name}"

class AND(Circuit):
    def __init__(self) -> None:
        super().__init__("AND", 2, 1)
    
    def update(self):
        self.outputState = self.inputs[0].state & self.inputs[1].state
