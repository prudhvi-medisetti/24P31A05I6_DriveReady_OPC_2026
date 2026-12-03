import uuid
from team import run_team
from langgraph.types import Command
print('Preety Phool Flowers Day 8 | Local owner-operated demonstration')
while True:
    text=input('Request (or exit): ').strip()
    if text.lower()=='exit': break
    tid=uuid.uuid4().hex
    owner=text.startswith('/marketing ')
    try:
        r=run_team({'message':text,'request_id':tid,'is_owner':owner,'done':[]},tid)
        print(r.get('reply',''))
        if r.get('__interrupt__'):
            print(r['__interrupt__'][0].value['order'])
            decision=input('Owner approval (yes/no): ').strip().lower()
            r=run_team(Command(resume='yes' if decision=='yes' else 'no'),tid)
            print(r['reply'])
    except Exception as e: print('Request failed:',type(e).__name__)
