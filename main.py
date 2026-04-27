import agentpy as ap
from MachineAgent import MachineAgent
from OrderAgent import OrderAgent

class ManufacturingModel(ap.Model):
    setup_ran = False
    machines = []
    def setup(self):
        if self.setup_ran == False:
            # 1. Instantiate agents (passing arguments to their setup method)
            self.machines = ap.AgentList(self, 4, MachineAgent, capability=ap.AttrIter(["Drilling", "Milling", "Drilling", "Drilling"]))

            self.order = ap.AgentList(self, 1, OrderAgent, required_operation="Drilling")

            # 2. Give the OrderAgent a "Contact List" of machines
            # We access the first (and only) order agent in the list
            self.order.target_machines = self.machines

            self.setup_ran = True

    def step(self):
        """ Call a method for every agent. """
        self.order.step()
        self.machines.step()


if __name__ == '__main__':
    parameters = {
        'steps': 3
    }
    model = ManufacturingModel(parameters)
    model.setup()
    model.run()