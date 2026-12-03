import asyncio, logging, os, uuid
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import Application, CommandHandler, MessageHandler, CallbackQueryHandler, filters
from langgraph.types import Command
from team import run_team
from tools import MENU
logging.basicConfig(level=logging.INFO,handlers=[logging.FileHandler('team.log'),logging.StreamHandler()])
logging.getLogger('httpx').setLevel(logging.WARNING)
OWNER=int(os.getenv('OWNER_CHAT_ID','0'))
pending={}; history={}
async def start(u,c):
    await u.message.reply_text('Welcome to Preety Phool Flowers! Ask about flowers or place an order. /menu lists prices. /reset clears your draft.')
async def myid(u,c): await u.message.reply_text(str(u.effective_user.id))
async def menu(u,c): await u.message.reply_text('Estimated prices (INR):\n'+'\n'.join(f'{k}: Rs {v}' for k,v in MENU.items()))
async def reset(u,c):
    history.pop(u.effective_chat.id,None); await u.message.reply_text('Draft cleared. Pending approvals are not cancelled.')
async def message(u,c):
    chat=u.effective_chat.id; owner=u.effective_user.id==OWNER
    if chat in pending.values():
        await u.message.reply_text('Your existing booking is awaiting approval.'); return
    if not OWNER:
        await u.message.reply_text('Owner setup incomplete. Use /myid.'); return
    tid=uuid.uuid4().hex
    h=history.setdefault(chat,[]); h.append(u.message.text[:3000]); h[:]=h[-8:]
    try:
        r=await asyncio.to_thread(run_team,{'message':'\n'.join(h),'request_id':tid,'is_owner':owner,'done':[]},tid)
        if r.get('__interrupt__'):
            o=r['__interrupt__'][0].value['order']
            buttons=InlineKeyboardMarkup([[InlineKeyboardButton('Approve',callback_data='yes|'+tid),InlineKeyboardButton('Decline',callback_data='no|'+tid)]])
            await c.bot.send_message(OWNER,f"Booking: {o['name']} | {o['qty']} x {o['item']} | {o['date']} | Rs {o['total']}",reply_markup=buttons)
            pending[tid]=chat; history.pop(chat,None)
        await u.message.reply_text(str(r.get('reply','Please contact the flower shop.'))[:4000])
    except Exception:
        logging.exception('Request failed'); await u.message.reply_text('Unable to process the request. Please contact the flower shop.')
async def button(u,c):
    q=u.callback_query
    if q.from_user.id!=OWNER:
        await q.answer('Owner only',show_alert=True); return
    await q.answer(); decision,tid=q.data.split('|',1)
    if tid not in pending: await q.edit_message_text('Already handled or expired.'); return
    chat=pending[tid]
    try: r=await asyncio.to_thread(run_team,Command(resume=decision),tid)
    except Exception:
        logging.exception('Approval processing failed'); await q.message.reply_text('Processing failed. Check records and logs before retrying.'); return
    pending.pop(tid,None)
    status='Declined' if decision=='no' else f"Approved | {r.get('storage')} | Email sent: {r.get('email_sent')}"
    await q.edit_message_text(q.message.text+'\n'+status)
    await c.bot.send_message(chat,r['reply'])
def main():
    app=Application.builder().token(os.environ['TELEGRAM_BOT_TOKEN']).build()
    for cmd,fn in [('start',start),('myid',myid),('menu',menu),('reset',reset)]: app.add_handler(CommandHandler(cmd,fn,filters=filters.ChatType.PRIVATE))
    app.add_handler(CallbackQueryHandler(button,pattern=r'^(yes|no)\|[0-9a-f]{32}$'))
    app.add_handler(MessageHandler(filters.ChatType.PRIVATE & filters.TEXT & ~filters.COMMAND,message))
    app.run_polling()
if __name__=='__main__': main()
