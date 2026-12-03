from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from agents import sales, marketing, owner_approval, operations, decline
class TeamState(TypedDict,total=False):
    message:str
    request_id:str
    is_owner:bool
    reply:str
    order:dict
    approved:bool
    invoice:str
    storage:str
    email_sent:bool
    done:list
    next:str
def supervisor(s):
    done=s.get('done',[])
    if 'operations' in done or 'decline' in done or 'marketing' in done: nxt='finish'
    elif 'sales' in done: nxt='approval' if s.get('order') else 'finish'
    elif s.get('is_owner') and any(x in s['message'].lower() for x in ('post','promotion','marketing','caption','advertisement')): nxt='marketing'
    else: nxt='sales'
    return {'next':nxt}
b=StateGraph(TeamState)
for n,f in [('supervisor',supervisor),('sales',sales),('marketing',marketing),('approval',owner_approval),('operations',operations),('decline',decline)]: b.add_node(n,f)
b.add_edge(START,'supervisor')
b.add_conditional_edges('supervisor',lambda s:s['next'],{'sales':'sales','marketing':'marketing','approval':'approval','finish':END})
b.add_conditional_edges('approval',lambda s:'operations' if s.get('approved') else 'decline',{'operations':'operations','decline':'decline'})
for n in ('sales','marketing','operations','decline'): b.add_edge(n,'supervisor')
graph=b.compile(checkpointer=InMemorySaver())
def run_team(payload,tid):
    return graph.invoke(payload,{'configurable':{'thread_id':tid},'recursion_limit':15})
