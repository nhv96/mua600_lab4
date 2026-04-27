import agentpy as ap
import random as rn

class MachineAgent(ap.Agent):
    def setup(self, capability):
        self.my_capability = capability
        self.inbox = []
        print(f">> Hello! Machine Agent {self.id} is ready. My argument is: {self.my_capability}")

    def step(self):
        print(">> Machine Agent is waiting for work...\n")

        for msg in self.inbox.copy(): # Copy so we can safely remove items
            self._ingest_msg(msg)
            self.inbox.remove(msg) # Clear message after reading

    def _ingest_msg(self, msg):
        if msg["performative"] == "CFP" and self.my_capability == msg["required_operation"]:
            print(f">> [Agent: Machine {self.my_capability} {self.id}] Received request: {msg['content']} from Order {msg['sender'].id}")

            bid_time = self._gen_time()

            message = {
                "performative": "PROPOSE",
                "sender": self,
                "sender_id": self.id,
                "content": bid_time
            }

            self.model.order.inbox.append(message)
        elif msg["performative"] == "ACCEPT":
            print(f">> [Agent: Machine {self.my_capability} {self.id}] Received accept message")
        elif msg["performative"] == "REJECT":
            print(f">> [Agent: Machine {self.my_capability} {self.id}] Received reject message")

    def _gen_time(self):
        t = rn.randint(10, 50)
        return t
