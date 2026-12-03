# Preety Phool Flowers — Day 8
An AI workforce with a supervisor. Adapted from the supplied Day 8 trainer tutorial. Local terminal only; Day 9 integrations are intentionally absent.

## Setup (Windows PowerShell)
Python 3.12 recommended. Open the extracted project folder in VS Code.

```powershell
py -3.12 -m venv .venv
Set-ExecutionPolicy -Scope Process RemoteSigned
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
notepad .env
```
Enter your Groq key, save and run `python app.py`. Do not upload `.env`, logs or customer records to GitHub. Chroma may download an embedding model on first FAQ use. Local policy text is the fallback. Use `/new` to start a fresh customer conversation.

## Owner problems and role cards
| Role | Job | Tools | Reads | Writes | Approval | Never |
|---|---|---|---|---|---|---|
| Marketing | Draft flower offers and posts | None | message | post, reply, done | Owner reviews before publishing | Invent discounts or publish |
| Sales & Support | Answer questions and collect orders | get_price, is_open, search_faq | message | order, reply, done | Orders need owner approval | Save orders or promise delivery |
| Operations | Save approved orders and generate invoice | save_order | order, approved | invoice, reply, done | Required before saving | Save unapproved orders |
| Supervisor | Select next agent | Structured model output and rules | message, order, done, approved | next | Cannot bypass approval | Repeat completed work |

## Shared-state contract
See TeamState comments in team.py. The owner_approval node is the sole writer of approved. The app generates a new thread ID per request; recent conversation is passed for follow-up questions. Terminal is a trusted owner-operated demo, not public authentication.

## Sign-off
Use tests/tests.csv for the trainer's five checks and an incomplete-order check. Approved orders go to data/orders.csv; declined orders do not. Logs go to team.log. Sample prices, hours and policies are demonstration values; replace them with actual shop details before production use.

## Loop experiment
In a temporary copy, remove completion rules from the supervisor, allow repeated sales routing, and lower recursion_limit in app.py to 6. Observe GraphRecursionError and team.log, then restore the original. Do not run the experiment against real customer data. Normal code uses a limit of 15.

## Verification
Python source syntax checked when packaged. Live Groq and Chroma execution requires installed dependencies, network access and your key. No claim of live sign-off is made.
