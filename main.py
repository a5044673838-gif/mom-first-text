"""Write the competition entry to /output/entry.txt.

The joke is compression: in one all-caps burst, a mom introduces
herself like a stranger, picks a fight with autocorrect, firmly denies
being a duck, delivers the actual payload (Sunday dinner), and then
rejects the very medium she just learned -- "DO NOT TEXT BACK. CALL."
Each short sentence lands like a separate jab of one thumb.

The entry is 109 characters, within the 120-character limit.
"""

from pathlib import Path

ENTRY = (
    "HELLO THIS IS YOUR MOTHER. STOP CORRECTING ME, PHONE. "
    "I AM NOT A DUCK. DINNER SUNDAY. DO NOT TEXT BACK. CALL."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
