# AI Course with Code: code for every episode

Python code for the **AI Course with Code** series by **@addywithai**. Each folder matches one episode and has its own `README.md`.

## How to run any lecture

```bash
cd <folder>
python -m venv .venv
# Windows: .venv\Scripts\activate    macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt   # if the folder has one
cp .env.example .env              # only if the folder has one, then paste your own key
```

Then follow the run steps in that folder's `README.md`. Never commit your `.env` file; it is already in `.gitignore`.

Python 3.10 or newer.

## Episodes

| # | Episode | Code |
|---|---|---|
| 1 | Your First AI Program in Python | [01-first-ai-program-python](01-first-ai-program-python) |
| 2 | The LangChain Ecosystem | [02-langchain-ecosystem](02-langchain-ecosystem) |
| 3 | Learn the NGINX HTTP/2 RCE Bugs (check_nginx.py, read-only version checker): checks if your NGINX version and HTTP/2 setting are exposed, no traffic sent (2026-11-19) | [03-nginx-http2-rce-vulnerabilities](03-nginx-http2-rce-vulnerabilities) |
| 4 | Learn RSA-2048: Did AI Really Crack It? (toy_rsa.py): RSA with tiny primes, encrypt / decrypt / split, educational only (2026-11-30) | [04-rsa-2048-ai-crack-rumor](04-rsa-2048-ai-crack-rumor) |
| 5 | Learn Automated Red-Teaming (attacker + judge + DO NOT SHIP gate): an automated red-team loop for a toy chatbot, stdlib only, stand-in models, defensive (2026-12-06) | [05-automated-red-teaming-loop](05-automated-red-teaming-loop) |
| 6 | Learn AI Model Security: How a Downloaded Model Hijacks Your PC (model_gate.py + pickle scanner + allow-list loader + safetensors by hand): why pickle model files run code on load, and a gate that checks hashes, format and custom code before loading; stdlib only, harmless TEST- payload, defensive (2026-12-06) | [06-downloaded-ai-model-hijack](06-downloaded-ai-model-hijack) |
