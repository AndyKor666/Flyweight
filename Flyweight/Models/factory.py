from Models.concrete import ConcreteFlyweight

class FlyweightFactory:

    def __init__(self):
        self._flyweights = {}

    def getFlyweight(self, key):
        if key not in self._flyweights:
            print(f"/|\ Creating new Flyweight for key: {key}")
            self._flyweights[key] = ConcreteFlyweight(key)
        else:
            print(f"\|/ Reusing existing Flyweight for key: {key}")
        return self._flyweights[key]

    def listFlyweights(self):
        return list(self._flyweights.keys())