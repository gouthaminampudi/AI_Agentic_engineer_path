import json
from datetime import datetime
from pathlib import Path

LOG_DIR = Path("logs")
LOG_DIR.mkdir(exist_ok=True)

LOG_FILE = LOG_DIR / "chat_log.jsonl"

def log_interaction(user_text: str, assistant_text: str, persona: str) -> None:
    record = {
        "timestamp": datetime.utcnow().isoformat(),
        "persona": persona,
        "user": user_text,
        "assistant": assistant_text,
    }

    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(json.dumps(record) + "\n")