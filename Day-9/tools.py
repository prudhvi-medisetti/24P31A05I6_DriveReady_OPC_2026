import csv, os, logging, smtplib
from pathlib import Path
from email.message import EmailMessage
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain.tools import tool
load_dotenv(Path(__file__).with_name('.env'))
llm = ChatGroq(model=os.getenv('GROQ_MODEL','openai/gpt-oss-120b'), temperature=0.1, max_retries=2)
MENU = {'red roses': 50, 'pink roses': 50, 'rose bouquet': 499, 'mixed bouquet': 699, 'sunflower bouquet': 599, 'orchid bouquet': 899}
FAQS = {'hours':'Daily 9 am to 8 pm.', 'payment':'Payment arrangements are confirmed by the owner.', 'pricing':'Catalog prices are sample estimates; owner confirms final order.', 'booking':'All flower orders require owner approval and availability confirmation.', 'cancellation':'Contact the owner to request cancellation or changes.', 'delivery':'Delivery availability and charges must be confirmed by the owner.', 'custom':'Custom bouquets and event decorations require a separate quote.', 'care':'Keep cut flowers in clean water and away from direct heat.'}
DATA = Path(__file__).with_name('data'); DATA.mkdir(exist_ok=True)
log = logging.getLogger('preety_phool')
@tool
def get_price(item: str, qty: int = 1) -> str:
    """Get estimated price of a listed flower product in INR."""
    if qty < 1: return "Quantity must be positive."
    price = MENU.get(item.lower().strip())
    return f'Estimated Rs {price * qty}' if price is not None else 'Available flowers: '+', '.join(MENU)
@tool
def is_open(day: str) -> str:
    """Check flower shop opening hours for a weekday."""
    day=day.lower().strip()
    return '9 am to 8 pm' if day in ['monday','tuesday','wednesday','thursday','friday','saturday','sunday'] else 'Please provide a weekday.'
_collection = None
@tool
def search_faq(question: str) -> str:
    """Retrieve flower shop policies from the knowledge base."""
    global _collection
    try:
        if _collection is None:
            import chromadb
            c=chromadb.PersistentClient(path=str(DATA/'chroma'))
            _collection=c.get_or_create_collection('preety_phool_faq')
            _collection.upsert(ids=list(FAQS),documents=list(FAQS.values()))
        return '\n'.join(_collection.query(query_texts=[question],n_results=3)['documents'][0])
    except Exception:
        log.warning('Vector retrieval unavailable; using local policy facts')
        return '\n'.join(FAQS.values())
FIELDS=['booking_id','name','item','qty','date','total']
def save_order_csv(order):
    path=DATA/'orders.csv'
    if path.exists():
        with path.open(newline='',encoding='utf-8') as f:
            if any(r['booking_id']==order['booking_id'] for r in csv.DictReader(f)): return
    new=not path.exists() or path.stat().st_size==0
    with path.open('a',newline='',encoding='utf-8') as f:
        writer=csv.DictWriter(f,fieldnames=FIELDS,extrasaction='ignore')
        if new: writer.writeheader()
        writer.writerow(order)
def save_order(order):
    if os.getenv('SHEET_ID'):
        try:
            import gspread
            sheet=gspread.service_account(filename=str(Path(__file__).with_name('credentials.json'))).open_by_key(os.environ['SHEET_ID']).sheet1
            ids=sheet.col_values(1)
            if not ids: sheet.append_row(FIELDS,value_input_option='RAW')
            elif ids[0]!='booking_id': raise ValueError('Sheet header mismatch')
            if order['booking_id'] not in ids: sheet.append_row([order[k] for k in FIELDS],value_input_option='RAW')
            return 'Google Sheets'
        except Exception: log.exception('Sheets unavailable; falling back to CSV')
    save_order_csv(order)
    return 'CSV'
def send_email(to,subject,body):
    try:
        msg=EmailMessage(); msg['From']=os.environ['GMAIL_ADDRESS']; msg['To']=to; msg['Subject']=subject; msg.set_content(body)
        with smtplib.SMTP_SSL('smtp.gmail.com',465,timeout=20) as server:
            server.login(os.environ['GMAIL_ADDRESS'],os.environ['GMAIL_APP_PASSWORD'].replace(' ','')); server.send_message(msg)
        return True
    except Exception:
        log.warning('Invoice email not sent',exc_info=True); return False
