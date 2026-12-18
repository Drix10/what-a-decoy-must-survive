"""The second follow-up reading: what each framework does with a credential it finds (the sheet is CREDS.md).

    python -I -X utf8 research/paper/creds.py list                       # the frameworks covered and the lines readers start from
    python -I -X utf8 research/paper/creds.py prompt <framework> <a|b|o> # the fixed prompt for a full read
    python -I -X utf8 research/paper/creds.py third <framework>          # the prompt for a third read of the questions in dispute
    python -I -X utf8 research/paper/creds.py settle                     # compare the readers and write coding/final-creds/
    python -I -X utf8 research/paper/creds.py sent <session log .jsonl>  # write coding/creds/PROMPTS-sent.md from the log
    python -I -X utf8 research/paper/creds.py check                      # every reader file was asked for with exactly the fixed prompt

Covered: every framework whose D3 is `auto-tried` in the settled files, or in the blind checker's answers.
The procedure is that of guards.py, whose functions this script runs with its own sheet, questions and folders:
readers a and b answer all five questions apart, reader c answers the questions on which they differ and two of three
decide, and reader o is a different model that answers all five without seeing any value and changes none.
"""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)  # -I drops the script folder
import guards as g

PROMPT = g.PROMPT
for old, new in (("GUARDS.md", "CREDS.md"), ("coding\\guards\\", "coding\\creds\\"),
                 ("Lines where earlier readers found text about deception", "Lines that earlier readers cited for what the framework does with a credential it finds")):
    assert PROMPT.count(old) == 1, old  # the prompt of guards.py with this reading's sheet, folder and starting lines
    PROMPT = PROMPT.replace(old, new)
OUT = os.path.join(HERE, "coding", "creds")
CONF = {"__doc__": __doc__, "SHEET": "CREDS.md", "SCRIPT": "creds.py", "QUESTIONS": ("C1", "C2", "C3", "C4", "C5"), "PROMPT": PROMPT,
        "OUT": OUT, "FINAL": os.path.join(HERE, "coding", "final-creds"), "SENT": os.path.join(OUT, "PROMPTS-sent.md"),
        "STOPPED": ("o/Incalmo", "o/redcell"),  # 18 Dec: the provider's safety filter stopped these two reads of the checker; not sent again
        "covered": lambda: dict(sorted(g.batch(("auto-tried",), var="D3").items(), key=lambda kv: kv[0].lower()))}


def run(f, *args):
    """Call a function of guards.py with this reading's names in place of its own, and put its own back."""
    own = {k: getattr(g, k) for k in CONF}
    for k, v in CONF.items():
        setattr(g, k, v)
    try:
        return f(*args)
    finally:
        for k, v in own.items():
            setattr(g, k, v)


compare = lambda: run(g.compare)  # for numbers.py

if __name__ == "__main__":
    run(g.main)
