import os
from pathlib import Path

ENTRY = (
    "My alarm filed for divorce at 6:40, kept the snooze button in the "
    "settlement, and wakes me every nine minutes to announce she could "
    "have saved my 8:00 meeting. We are both late; she is thriving."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    target.chmod(0o644)


if __name__ == "__main__":
    main()
