from abc import ABC, abstractmethod

class Flyweight(ABC):

    @abstractmethod
    def operation(self, extrinsic_state):
        pass