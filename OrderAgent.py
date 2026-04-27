import agentpy as ap

STATE_SEEKING_MACHINE = 'seeking_machine'
STATE_WAITING_FOR_BIDS = 'waiting_for_bids'
STATE_BID_ASSIGNED = 'bid_assigned'

class OrderAgent(ap.Agent):
    def setup(self, required_operation):
        self.my_operation = required_operation
        self.inbox = []
        self.state = STATE_SEEKING_MACHINE
        self.collected_proposes = {}
        print(f">> Hello! Order Agent {self.id} is ready. My argument is: {self.my_operation}")

    def step(self):
        if self.state == STATE_SEEKING_MACHINE:
            # Do one-shot logic here, then change state
            print('>> Looking for machines\n')
            print(f'>> Found {len(self.target_machines)} machines')
            message = {
                "performative": "CFP",
                "sender": self,
                "content": "Job_Request",
                "required_operation": "Drilling"
            }

            for machine in self.target_machines:
                machine.inbox.append(message)

            self.state = STATE_WAITING_FOR_BIDS

        elif self.state == STATE_WAITING_FOR_BIDS:
            print('>> Waiting for bids\n')
            if len(self.inbox) > 0:
                for msg in self.inbox.copy(): # Copy so we can safely remove items
                    self._ingest_msg(msg)
                    self.inbox.remove(msg) # Clear message after reading

            print(f">> Collected all proposes {self.collected_proposes}")

            self._award_winner()

            self.state = STATE_BID_ASSIGNED

    def _ingest_msg(self, msg):
        if msg["performative"] == "PROPOSE":
            print(f"Found propose {msg}")
            self.collected_proposes[msg['sender_id']] = msg['content']

    def _award_winner(self):
        winner = min(self.collected_proposes, key=self.collected_proposes.get)

        print(f">> Winner is Machine {winner}")

        accept_msg = {
            "performative": "ACCEPT",
            "sender": self,
            "content": "You win!"
        }

        reject_msg = {
            "performative": "REJECT",
            "sender": self,
            "content": "You lose!"
        }

        for machine in self.target_machines:
            if machine.id == winner:
                machine.inbox.append(accept_msg)
            else:
                machine.inbox.append(reject_msg)