from functools import reduce

type Wire = "Wire"

class BaseComponent:
    def __init__(self, name: str, input_count: int, output_count: int) -> None:
        self.name: str = name
        self.input_count: int = input_count
        self.output_count: int = output_count
        self.inputs: list[Wire | None] = [None for _ in range(input_count)]
        self.outputs: list[Wire | None] = [None for _ in range(output_count)]

        self.dirty: bool = False
        self.value: list[int] = [0 for _ in range(output_count)]
        self.new_value: list[int] = [0 for _ in range(output_count)]

        self.eval_kargs = {}

    def evaluate(self) -> None:
        pass

    def is_different(self) -> bool:
        self.evaluate(**self.eval_kargs)
        print(f"Diff: {self.name} : {self.new_value=}")
        return self.new_value != self.value

    def update(self) -> None:
        self.dirty = False
        for i, v in enumerate(self.new_value):
            if self.value[i] == v:
                continue
            self.value[i] = v
            self.outputs[i].update()

    def connect_input(self, wire: Wire, input_id: int) -> None:
        self.inputs[input_id] = wire
        wire.sending_to.append(self)
        wire.sending_ids.append(input_id)
        Simulation.enqueue_update(self)
    
    def connect_output(self, wire: Wire, output_id: int) -> None:
        self.outputs[output_id] = wire
        wire.update()
    
    def get_output_value(self, output_id: int) -> int:
        return self.value[output_id]
    
    def __repr__(self) -> str:
        return f"<{self.name}({self.value=}, {self.dirty=})>"

class Wire:
    def __init__(self, receive_from: BaseComponent, receive_id: int) -> None:
        self.receive_from: BaseComponent = receive_from
        self.receive_id: int = receive_id
        self.sending_to: list[BaseComponent] = []
        self.sending_ids: list[int] = []

        self.value: int = 0

        self.receive_from.connect_output(self, receive_id)
    
    def update(self) -> bool:
        new_value: int = self.receive_from.get_output_value(self.receive_id)
        if self.value == new_value:
            return False
        
        self.value = new_value
        for component in self.sending_to:
            Simulation.enqueue_update(component)
        return True

    def __repr__(self) -> str:
        return f"<Wire({self.receive_from}, {", ".join([str(c) for c in self.sending_to])}) = {self.value}>"

class Simulation:
    next_queue: list[BaseComponent] = []
    current_queue: list[BaseComponent]
    
    @classmethod
    def enqueue_update(cls, component: BaseComponent) -> None:
        if component.dirty:
            return
        cls.next_queue.append(component)
        component.dirty = True
    
    @classmethod
    def step_one(cls) -> bool:
        print(f"{cls.next_queue=}")
        cls.current_queue = [component for component in cls.next_queue if component.is_different()]
        cls.next_queue = []
        print(f"{cls.current_queue=}")
        for component in cls.current_queue:
            component.update()
        return len(cls.current_queue) != 0

    @classmethod
    def step_till_same(cls, max_steps=100_000) -> int:
        for step in range(max_steps):
            if not cls.step_one():
                return step

class Input(BaseComponent):
    def __init__(self) -> None:
        super().__init__("Input", 0, 1)
    
    # def evaluate(self, val: int = 0):
    #     self.new_value = [val]

class Output(BaseComponent):
    def __init__(self) -> None:
        super().__init__("Output", 1, 0)
    
    def evaluate(self):
        print(f"EVAL: Output : {self.inputs[0].value}")
    

class And(BaseComponent):
    def __init__(self) -> None:
        super().__init__("And", 2, 1)
    
    def evaluate(self) -> bool:
        self.new_value = [reduce(lambda x, y: x & y, (0 if inp is None else inp.value for inp in self.inputs))]
        # print(f"AND = {self.new_value}")

class Or(BaseComponent):
    def __init__(self) -> None:
        super().__init__("Or", 2, 1)
    
    def evaluate(self) -> bool:
        self.new_value = [reduce(lambda x, y: x | y, (0 if inp is None else inp.value for inp in self.inputs))]

class Not(BaseComponent):
    def __init__(self) -> None:
        super().__init__("Not", 1, 1)
    
    def evaluate(self) -> bool:
        self.new_value = [~self.value[0] + 2]
        print(f"EVAL: {self.name} : {self.value=}, {self.new_value=}")

def test3():
    input_gate: Input = Input() # 0
    not_gate: Not = Not() # 0
    output: Output = Output() # 0

    wire1: Wire = Wire(input_gate, 0) # 0

    not_gate.connect_input(wire1, 0) # Dirty, 0

    wire2: Wire = Wire(not_gate, 0) # 0

    output.connect_input(wire2, 0) # 0

    print(wire1)
    print(wire2)

    Simulation.step_till_same()

    print(wire1)
    print(wire2)

    input_gate.new_value = [1]
    Simulation.enqueue_update(input_gate)

    Simulation.step_till_same()

    print(wire1)
    print(wire2)

def test1():
    input1: Input = Input()
    input2: Input = Input()

    wire1: Wire = Wire(input1, 0)
    wire2: Wire = Wire(input2, 0)

    and_gate: And = And()
    and_gate.connect_input(wire1, 0)
    and_gate.connect_input(wire2, 1)

    wire3: Wire = Wire(and_gate, 0)
    
    output: Output = Output()
    output.connect_input(wire3, 0)

    Simulation.step_till_same()

    print(wire1)
    print(wire2)
    print(wire3)

    input1.new_value = [1]
    input1.dirty = False
    input2.new_value = [1]
    input2.dirty = False

    print("Connected all components")

    Simulation.enqueue_update(input1)

    Simulation.step_till_same()

    Simulation.enqueue_update(input2)

    Simulation.step_till_same()

    print(wire1)
    print(wire2)
    print(wire3)

def test2():
    input1: Input = Input()
    input2: Input = Input()
    and_gate1: And = And()
    and_gate2: And = And()
    or_gate: Or = Or()
    not_gate1: Not = Not()
    not_gate2: Not = Not()
    output: Output = Output()

    wire1: Wire = Wire(input1, 0)
    wire2: Wire = Wire(input2, 0)

    not_gate1.connect_input(wire2, 0)
    not_gate2.connect_input(wire1, 0)

    wire3: Wire = Wire(not_gate1, 0)
    wire4: Wire = Wire(not_gate2, 0)

    and_gate1.connect_input(wire1, 0)
    and_gate1.connect_input(wire3, 1)

    and_gate2.connect_input(wire4, 0)
    and_gate2.connect_input(wire2, 1)

    wire5: Wire = Wire(and_gate1, 0)
    wire6: Wire = Wire(and_gate2, 0)

    or_gate.connect_input(wire5, 0)
    or_gate.connect_input(wire6, 1)

    wire7: Wire = Wire(or_gate, 0)

    output.connect_input(wire7, 0)

    # print(Simulation.next_queue)

    # Simulation.next_queue = []

    Simulation.enqueue_update(input1)
    # Simulation.enqueue_update(input2)

    Simulation.step_till_same()

def main():
    test1()

if __name__ == "__main__":
    main()
