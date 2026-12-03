# Preety Phool Flowers — Day 9

Standalone workshop project: flower shop multi-agent AI, not connected to the existing website.

## Setup (Windows PowerShell)

```powershell
py -3.12 -m venv .venv
Set-ExecutionPolicy -Scope Process RemoteSigned
.\\.venv\\Scripts\\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
notepad .env
python app.py
```

Enter GROQ\_API\_KEY. Day 8: terminal, supervisor, Sales \& Support, Marketing, Operations, Chroma FAQ retrieval, owner approval and CSV. Try `I am Ravi. I want 10 red roses for pickup on 24 December 2026` (adjust date if needed). Approve or decline at prompt. Marketing: `/marketing Write a birthday bouquet promotion`.

## Day 9

Set TELEGRAM\_BOT\_TOKEN, run `python bot.py`, send /myid from owner's private chat, set OWNER\_CHAT\_ID, restart. Owner must start bot. For Google Sheets enable Sheets API, share a blank sheet with the service account as editor, save service account JSON as credentials.json, set SHEET\_ID. First tab headers: booking\_id,name,item,qty,date,total. For email set GMAIL\_ADDRESS, GMAIL\_APP\_PASSWORD (personal Gmail with 2-step verification) and OWNER\_EMAIL. Owner receives an order estimate, not a tax invoice. Customer receives Telegram confirmation.

## Tests to perform

* Price query: no approval. Complete order: owner gets buttons; approval saves one row or CSV and sends confirmation. Decline: no record or invoice. Customer cannot impersonate owner. Owner marketing creates a draft only. Missing details: send follow-up messages on Telegram. Sheet failure: CSV backup. Email failure: owner sees failure status.

## Limitations

Prices, catalog and policies are sample values; replace with actual business information. No live inventory, delivery booking, payment or existing website integration. Pending approvals and history are in memory; restart expires them. Only one bot process. RAG may require initial embedding download; local FAQ fallback available. Live APIs have not been tested. Do not commit .env or credentials.json. Use your own keys. Terminal assumes trusted local operator.

