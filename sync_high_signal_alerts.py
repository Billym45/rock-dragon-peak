import json
from datetime import datetime, timezone
from pathlib import Path

DELTA_SRC = Path.home() / "builds" / "logs" / "delta_alerts.json"
OUT_DIR = Path(__file__).resolve().parent / "incoming_drive"
OUT_DIR.mkdir(parents=True, exist_ok=True)
OUT_FILE = OUT_DIR / "high_signal_queue.json"

if not DELTA_SRC.exists():
    print("Missing delta_alerts.json")
    raise SystemExit(0)

delta = json.loads(DELTA_SRC.read_text(encoding="utf-8"))
high_signal = delta.get("high_signal_new", [])

payload = {
    "synced_utc": datetime.now(timezone.utc).isoformat(),
    "source_generated_utc": delta.get("generated_utc"),
    "alert_count": len(high_signal),
    "alerts": high_signal,
}
OUT_FILE.write_text(json.dumps(payload, indent=2), encoding="utf-8")

print(f"Synced high-signal alerts : {len(high_signal)}")
print(f"Output queue              : {OUT_FILE}")
