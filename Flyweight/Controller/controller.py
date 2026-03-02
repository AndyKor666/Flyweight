class FlyweightController:

    def __init__(self, factory, view):
        self.factory = factory
        self.view = view

    def run(self):
        fly1 = self.factory.getFlyweight("TreeTypeA")
        fly2 = self.factory.getFlyweight("TreeTypeA")
        fly3 = self.factory.getFlyweight("TreeTypeB")

        result1 = fly1.operation("x=10, y=20")
        result2 = fly2.operation("x=30, y=40")
        result3 = fly3.operation("x=50, y=60")

        self.view.show_results([result1, result2, result3])