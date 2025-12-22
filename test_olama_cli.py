# test_olama_cli.py
from app.data_loader import OlamaClient

c = OlamaClient(base_url="http://localhost:11434", model="phi3", timeout=30)
print("Sending test prompt... (HTTP-first, then CLI fallback)")
try:
    out = c.generate("Hello Planora test. Reply with one short sentence.")
    print("=== MODEL OUTPUT ===")
    print(out)
except Exception as e:
    print("ERROR:", e)