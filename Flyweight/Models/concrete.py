from Models.flyweight import Flyweight

class ConcreteFlyweight(Flyweight):

    def __init__(self, intrinsic_state):
        self.intrinsic_state = intrinsic_state

    def operation(self, extrinsic_state):
        return f"Intrinsic: {self.intrinsic_state} | Extrinsic: {extrinsic_state}"