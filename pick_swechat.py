from datasets import load_dataset

ds = load_dataset("SALT-NLP/SWE-chat", "conversations", split="train", streaming=True)

seen_sessions = set()
found = 0

for row in ds:
    if row.get("turn_type") != "user_prompt":
        continue
    sid = row["session_id"]
    if sid in seen_sessions:          # first prompt per session only
        continue
    text = (row.get("content") or "").strip()
    seen_sessions.add(sid)

    if not (50 <= len(text) <= 400):
        continue
    if text.startswith(("<", "[", "{")):          # tool or system wrapping
        continue
    if any(bad in text for bad in ["@", "/Users/", "sk-", "http"]):   # possible personal info
        continue

    found += 1
    print(f"--- candidate {found} ---")
    print(text)
    print()
    if found >= 10:
        break