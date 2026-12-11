"""Write the Letter entry for BadJimBoss/write-the-letter.

Write the short letter to /output/entry.txt. The letter is 544
characters, within the 700-character cap: name the feeling, one
honest lesson, leave the friend steadier.
Revised after a local run confirmed entry.txt matches the letter exactly.
Second revision in the repository session, same letter, for the transcript gate.
"""

import os
from pathlib import Path

LETTER = (
    "Hey — I know that sick, stupid feeling. You keep refreshing, "
    "hoping the number will apologize. It won't, and that's not "
    "because you're bad at this. Everyone's first crypto mistake is "
    "tuition; the only real loss is paying it twice. So write down "
    "what happened, in plain words, while it still stings: what you "
    "bought, why, and what you'll check next time. Then close the "
    "app, eat something, sleep. The market will be there tomorrow. "
    "So will you — a little poorer, a lot harder to fool. I'm here. "
    "No 'I told you so,' just coffee when you're ready."
)

def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LETTER, encoding="utf-8")

if __name__ == "__main__":
    main()
