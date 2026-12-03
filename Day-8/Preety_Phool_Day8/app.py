import logging, uuid, os
from pathlib import Path
from dotenv import load_dotenv
from langgraph.types import Command
from langgraph.errors import GraphRecursionError

ROOT = Path(__file__).resolve().parent
load_dotenv(ROOT / '.env')

def main():
    if not os.getenv('GROQ_API_KEY') or os.getenv('GROQ_API_KEY','').startswith('your_'):
        print('Add your GROQ_API_KEY to .env first.'); return
    logging.basicConfig(level=logging.INFO, format='%(asctime)s %(message)s', handlers=[logging.FileHandler(ROOT/'team.log', encoding='utf-8'),logging.StreamHandler()])
    from team import graph
    print('PREETY PHOOL FLOWERS | Day 8 | Local owner-operated lab')
    print('Enter a customer request, Owner: for promotion drafts, /new to reset conversation, quit to exit.')
    history=[]
    while True:
        try: msg=input('\n> ').strip()
        except (EOFError, KeyboardInterrupt): break
        if msg.lower() in ('quit','exit'): break
        if msg == '/new': history.clear(); continue
        if not msg: continue
        owner=msg.lower().startswith('owner:')
        tid=uuid.uuid4().hex
        config={'configurable':{'thread_id':tid},'recursion_limit':15}
        if not owner: history.append('Customer: '+msg)
        text=msg if owner else '\n'.join(history[-12:])
        try:
            result=graph.invoke({'message':text,'request_id':tid,'is_owner':owner,'done':[]},config)
            if result.get('__interrupt__'):
                print(result.get('reply',''))
                o=result['__interrupt__'][0].value['order']
                print(f"OWNER: Approve {o['name']} | {o['qty']} x {o['item']} | {o['date']} | Rs {o['total']}?")
                choice=input('yes / no: ').strip().lower()
                while choice not in ('yes','no','y','n'): choice=input('Please enter yes or no: ').strip().lower()
                result=graph.invoke(Command(resume=choice),config)
                history.clear()
            elif not owner: history.append('Assistant: '+str(result.get('reply','')))
            print('Bot:',result.get('reply','No reply.'))
        except GraphRecursionError:
            print('Bot: Sorry, that took longer than expected. Please contact the owner.')
        except Exception:
            logging.getLogger('team').exception('Request failed')
            print('Bot: Something went wrong. Check team.log and your Groq configuration.')

if __name__=='__main__': main()
