"""A text message from a dog who has just saved the house.

Entry for the make.fun bounty 'The Funniest Text Your Dog
Would Send You' (vinzsenzo, December 2026 run). The brief is
narrow on purpose: one single line of text, at most 160
characters, written to /output/entry.txt, and that line has
to read as the funniest text a dog would send its human if
the dog somehow had a phone and working thumbs.

This entry gives the dog a very serious incident report to
file. The mailman came again, the dog barked him off the
entire street from behind the window, a treat is therefore
owed, and the damaged cushion in the living room is a topic
the dog flatly refuses to discuss. The comedy is the tone:
deadpan, official, and quietly self-incriminating at the end.
A real dog would not waste characters on a greeting, a sign-off
or an explanation, so this one does not either.
"""

from pathlib import Path

ENTRY = (
    "Human, the mailman came again, I barked him off the whole "
    "street, you owe me a treat, and no, I will not explain the cushion."
)


def dog_text_holds(line: str) -> bool:
    """Verify the text is one clean dog line and nothing else.

    The line has to fit the brief's hard limits: a single line
    with no newline inside it, at most 160 characters long, and
    framed as a message addressed to the human. It also has to
    keep the two beats that make the joke land, the mailman
    incident report up front and the cushion refusal at the
    end, because dropping either one leaves only half a dog.
    """
    return (
        "\n" not in line
        and 0 < len(line) <= 160
        and line.startswith("Human,")
        and "mailman" in line
        and line.endswith("the cushion.")
    )


def treat_debt() -> int:
    """Count how many treats this text claims are owed.

    The answer is exactly one treat, mentioned once, because a
    well-trained negotiator asks for a single clear payment and
    does not muddy a successful street defence with itemised
    snack accounting or a second, greedier follow-up message.
    """
    return ENTRY.lower().count("treat")


def cushion_clause() -> str:
    """Return the closing refusal, from the comma before 'and no'.

    Keeping the refusal as its own slice makes it easy to check
    that a later edit never trims the punchline away: the dog's
    refusal to explain the cushion has to survive word for word,
    because that guilty little swerve is the whole payoff.
    """
    return ENTRY[ENTRY.index("and no"):]


def main() -> None:
    assert dog_text_holds(ENTRY), "the dog text must hold"
    assert treat_debt() == 1  # exactly one treat is owed
    assert cushion_clause().startswith("and no, I will not explain")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
