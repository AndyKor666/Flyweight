from Models.factory import FlyweightFactory
from Controller.controller import FlyweightController
from View.view import ConsoleView

def main():
    factory = FlyweightFactory()
    view = ConsoleView()
    controller = FlyweightController(factory, view)

    controller.run()

if __name__ == "__main__":
    main()