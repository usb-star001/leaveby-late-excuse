import os

TEXT = """LeaveBy gives you one exact leave-by minute for work. It syncs your calendar, checks traffic and trains every 60 seconds, and moves your alarm earlier when a delay would make you late.
- Lock-screen leave-by countdown
- One-tap update to Slack, Teams, or SMS: "Signal fault added 18 minutes; ETA 9:12"
- Auto-updates your boss if ETA slips 5+ minutes, delay notice attached
- History log so no excuse repeats
Download LeaveBy tonight: tomorrow your boss hears it from the app first."""


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
