Output of the script

```
% uv run main.py
>> Hello! Machine Agent 1 is ready. My argument is: Drilling
>> Hello! Machine Agent 2 is ready. My argument is: Milling
>> Hello! Machine Agent 3 is ready. My argument is: Drilling
>> Hello! Machine Agent 4 is ready. My argument is: Drilling
>> Hello! Order Agent 5 is ready. My argument is: Drilling
>> Looking for machines

>> Found 4 machines
>> Machine Agent is waiting for work...

>> [Agent: Machine Drilling 1] Received request: Job_Request from Order 5
>> Machine Agent is waiting for work...

>> Machine Agent is waiting for work...

>> [Agent: Machine Drilling 3] Received request: Job_Request from Order 5
>> Machine Agent is waiting for work...

>> [Agent: Machine Drilling 4] Received request: Job_Request from Order 5
Completed: 1 steps>> Waiting for bids

Found propose {'performative': 'PROPOSE', 'sender': MachineAgent (Obj 1), 'sender_id': 1, 'content': 20}
Found propose {'performative': 'PROPOSE', 'sender': MachineAgent (Obj 3), 'sender_id': 3, 'content': 34}
Found propose {'performative': 'PROPOSE', 'sender': MachineAgent (Obj 4), 'sender_id': 4, 'content': 46}
>> Collected all proposes {1: 20, 3: 34, 4: 46}
>> Winner is Machine 1
>> Machine Agent is waiting for work...

>> [Agent: Machine Drilling 1] Received accept message
>> Machine Agent is waiting for work...

>> [Agent: Machine Milling 2] Received reject message
>> Machine Agent is waiting for work...

>> [Agent: Machine Drilling 3] Received reject message
>> Machine Agent is waiting for work...

>> [Agent: Machine Drilling 4] Received reject message
Completed: 2 steps>> Machine Agent is waiting for work...

>> Machine Agent is waiting for work...

>> Machine Agent is waiting for work...

>> Machine Agent is waiting for work...

Completed: 3 steps
Run time: 0:00:00.000428
Simulation finished
```