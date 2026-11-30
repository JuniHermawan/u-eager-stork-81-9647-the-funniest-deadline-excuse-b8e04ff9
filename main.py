"""The Funniest Deadline Excuse -- make.fun entry.

The whole program is one job: put a single funny line, written for this
bounty, into the file the judge reads. It does nothing else -- no network,
no randomness, no files outside the repository -- so every run produces
the exact same bytes.

Why this line: it is an excuse a real person would actually say out loud
(a toddler renaming a work file), the laugh comes from a concrete detail
(the file is called 'poop') and the surprise of the second 'poop' landing
at the end, and the wording is fresh -- no dog ate my homework, no printer
jam, no Wi-Fi died. At 94 characters it is also short, which breaks ties
in its favour.

Drafted and rejected (20 candidates, judged on the brief: must be an excuse
a human gives for missing a deadline; surprise beats a mild smile; a
concrete detail beats a vague apology; must sound spoken, not written;
fresh wording beats the excuse everyone has heard):
 1. My laptop died at 11:58, and honestly, so did my will to finish this.
 2. The printer jammed, ate my report, then printed a blank page just to mock me.
 3. I got locked out of my own flat by my own front door. It has trust issues.
 4. My dog sat on my laptop and emailed my boss a blank document. He's never apologised.
 5. I was ready at 9, but my Wi-Fi went down and took my motivation with it.
 6. My cat walked across the keyboard and submitted a blank document before I could stop her.
 7. I finished it on time, then my laptop restarted for an update. The update took three hours. I watched.
 8. Traffic was fine. I just sat in the car for an hour practising what I'd say about being late.
 9. My alarm went off, I snoozed it, and then my phone died out of solidarity.
10. The file was done. Then I renamed it final_FINAL_v2_REAL.docx and lost it forever.
11. I got stuck in the lift with a trombone player. He wouldn't stop. Neither would the lift.
12. My neighbour's parrot learned my password and changed it. I have proof. The parrot does not.
13. My shoelace snapped, my bus left, and my phone fell in a puddle -- in that order.
14. The deadline moved, I swear. It was Friday yesterday. Today it's Thursday. I checked twice.
15. I emailed it at midnight. My email, apparently, believes in flexible working hours.
16. CHOSEN: My toddler renamed the report 'poop', so I spent two hours searching for a file called 'poop'.
17. I tripped over the charger, unplugged everything, and the whole office went dark. My bad.
18. The dog ate my draft, the cat sat on the backup, and the cloud synced the chaos.
19. I set five alarms. All five conspired against me. I have the screenshots.
20. My laptop froze, so I restarted it, and it chose today for a 45-minute update.
Runner-up was 11 (lift + trombone player): concrete and spoken, but its
laugh is one image where 16 gets two -- the rename, then the search.
"""

import os

# One line, one excuse. Written for this bounty; 94 characters, one line.
LINE = "My toddler renamed the report 'poop', so I spent two hours searching for a file called 'poop'."


def output_dir() -> str:
    """Where the judge expects entry.txt.

    The grader mounts the output directory at /output and names it through
    MAKEFUN_OUTPUT_DIR; OUTPUT_DIR is the local-testing alias, and /output
    is the fallback when neither is set.
    """
    for name in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        value = os.environ.get(name)
        if value:
            return value
    return "/output"


def main() -> None:
    line = LINE
    # Self-check gate, mirroring the sealed scorer: 1-120 characters,
    # a single line, not only white space.
    if not 1 <= len(line) <= 120:
        raise SystemExit("line must be 1-120 characters, got %d" % len(line))
    if "\n" in line or "\r" in line:
        raise SystemExit("line must be a single line")
    if not line.strip():
        raise SystemExit("line must not be only white space")
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
