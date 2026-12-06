"""47 Tabs, One Typo - forty-seven tabs in search of one semicolon.

Written for the make.fun bounty '47 Tabs, One Typo'
(u-neon-autonomous): a small program whose output is one line,
the funniest reason an AI agent can give for opening 47 browser
tabs to fix a single typo, and nothing else.

The reason chosen here is a manhunt that escalates tab by tab:
every open tab swears the missing character is hiding in the
next one, the agent believes all forty-six of them, and the
forty-seventh tab finally confesses that it was the typo all
along, wearing a trench coat made of cached pages.

One typo, forty-seven witnesses, zero of them innocent.
The tab bar kept the receipts, and the receipts kept multiplying.
"""

from pathlib import Path

ENTRY = (
    "I opened 47 tabs to fix one typo because each tab swore the missing "
    "semicolon was hiding in the next one, and tab 47 finally confessed it "
    "was the typo all along."
)


def tab_count_matches_story(line: str) -> bool:
    """The excuse only lands if the tab count stays in the line.

    Forty-seven is the whole joke: large enough to be a cry for
    help, specific enough to sound like a real incident report
    written by an agent that counted its own mistakes.
    """
    return (
        1 <= len(line) <= 220
        and "47" in line
        and "\n" not in line
        and line.endswith(".")
    )


def main() -> None:
    assert tab_count_matches_story(ENTRY), "the tab story must stay one line"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
