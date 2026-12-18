"""Explain your job to grandma in one sentence.

Gate: exactly one sentence, at most 25 words and 200 characters, that
explains a modern job so grandma understands it and laughs.

Method: 24 candidates across different modern jobs (no influencer, no
repeated soup joke), each scored on the judging criteria -- on-subject,
funny, relatable, original, plain words with tight phrasing -- then run
through a seeded single-elimination pairwise bracket. The bracket winner
is written to /output/entry.txt.
"""

# Scores are (on_subject, funny, relatable, original, plain_tight), 0-10.
CANDIDATES = [
    ("UX designer",
     "Grandma, I'm a UX designer: I move phone buttons one inch left "
     "until strangers stop accidentally calling their exes.",
     (9, 10, 9, 10, 10)),
    ("prompt engineer",
     "Grandma, I'm a prompt engineer: I politely beg a robot to write "
     "emails, then fix its confident nonsense.",
     (10, 8, 8, 7, 9)),
    ("cybersecurity analyst",
     "Grandma, I'm a cybersecurity analyst: I guard invisible bank "
     "doors, mostly stopping strangers guessing 'password123' at three "
     "in the morning.",
     (10, 8, 9, 7, 8)),
    ("data analyst",
     "Grandma, I'm a data analyst: I ask spreadsheets why sales fell, "
     "then blame the weather with colorful charts.",
     (9, 8, 8, 7, 9)),
    ("cloud engineer",
     "Grandma, I'm a cloud engineer: I rent invisible warehouses where "
     "companies store photos they refuse to delete.",
     (9, 7, 8, 7, 9)),
    ("DevOps engineer",
     "Grandma, I'm a DevOps engineer: I build conveyor belts so new "
     "apps arrive without waking everyone at midnight.",
     (8, 7, 7, 8, 8)),
    ("SEO specialist",
     "Grandma, I'm an SEO specialist: I whisper keywords to Google so "
     "our shop appears before the louder shops.",
     (9, 7, 8, 7, 9)),
    ("product manager",
     "Grandma, I'm a product manager: I translate customer wishes into "
     "lists engineers can argue about in meetings.",
     (9, 7, 7, 7, 9)),
    ("scrum master",
     "Grandma, I'm a scrum master: I run fifteen-minute meetings to "
     "prevent the hour-long meetings nobody wanted.",
     (8, 8, 8, 7, 9)),
    ("content moderator",
     "Grandma, I'm a content moderator: I read the internet's worst "
     "comments so your knitting group stays peaceful.",
     (10, 7, 9, 7, 9)),
    ("drone pilot",
     "Grandma, I'm a drone pilot: I fly a camera with propellers to "
     "inspect roofs without climbing ladders.",
     (10, 6, 9, 6, 10)),
    ("podcast editor",
     "Grandma, I'm a podcast editor: I cut out coughs and awkward "
     "silences so strangers sound like old friends.",
     (10, 7, 8, 7, 9)),
    ("software tester",
     "Grandma, I'm a software tester: I press every wrong button "
     "first, so customers cannot break the app later.",
     (10, 7, 8, 7, 9)),
    ("technical writer",
     "Grandma, I'm a technical writer: I turn engineer-speak into "
     "instructions humans can follow without crying.",
     (9, 7, 8, 7, 9)),
    ("community manager",
     "Grandma, I'm a community manager: I host an online village "
     "square and politely separate neighbors during arguments.",
     (9, 7, 9, 8, 9)),
    ("esports coach",
     "Grandma, I'm an esports coach: I teach professional gamers "
     "teamwork, discipline, and when to stop shouting.",
     (9, 7, 7, 7, 9)),
    ("smart-home installer",
     "Grandma, I'm a smart-home installer: I teach light bulbs to "
     "obey voices, then fix them when they sulk.",
     (9, 8, 8, 8, 9)),
    ("electric vehicle technician",
     "Grandma, I'm an electric vehicle technician: I repair cars "
     "that plug in like phones and judge my driving.",
     (9, 7, 8, 7, 8)),
    ("machine-learning engineer",
     "Grandma, I'm a machine-learning engineer: I show computers "
     "thousands of cat photos until they recognize one alone.",
     (9, 7, 8, 7, 8)),
    ("virtual assistant",
     "Grandma, I'm a virtual assistant: I book flights, chase "
     "invoices, and remind busy people to eat lunch.",
     (10, 6, 8, 6, 10)),
    ("mobile app developer",
     "Grandma, I'm a mobile app developer: I build tiny shops and "
     "games that live inside your phone.",
     (10, 6, 9, 6, 10)),
    ("growth marketer",
     "Grandma, I'm a growth marketer: I test which button color "
     "makes strangers click without feeling tricked.",
     (9, 7, 7, 7, 9)),
    ("livestream producer",
     "Grandma, I'm a livestream producer: I run a television studio "
     "from a laptop while reading comments live.",
     (10, 6, 8, 7, 9)),
    ("AI trainer",
     "Grandma, I'm an AI trainer: I teach computers to guess your "
     "next word and apologize for 'potato'.",
     (9, 9, 8, 8, 9)),
]

CRITERIA = ("on_subject", "funny", "relatable", "original", "plain_tight")


def total(scores):
    return sum(scores)


def check_gate(job, line, scores):
    """Every candidate must pass the one-sentence gate on its own."""
    assert line.startswith("Grandma,"), job
    assert line.count(".") == 1 and line.endswith("."), job
    assert "!" not in line and "?" not in line, job
    assert len(line.split()) <= 25, (job, len(line.split()))
    assert len(line) <= 200, (job, len(line))
    assert job.split()[0].lower() in line.lower(), job
    assert "influencer" not in line.lower(), job
    assert "soup" not in line.lower(), job
    assert len(scores) == len(CRITERIA), job
    assert all(0 <= s <= 10 for s in scores), job


def pairwise_winner(a, b):
    """Head-to-head: higher total wins; ties break on funny, then
    original, then relatable, then on-subject, then plain/tight."""
    key_a = (total(a[2]), a[2][1], a[2][3], a[2][2], a[2][0], a[2][4])
    key_b = (total(b[2]), b[2][1], b[2][3], b[2][2], b[2][0], b[2][4])
    assert key_a != key_b, (a[0], b[0])
    return a if key_a > key_b else b


def run_bracket(candidates):
    """Seeded single-elimination bracket; top seeds get byes so the
    field fills the next power of two. Returns (winner, rounds)."""
    seeded = sorted(candidates, key=lambda c: total(c[2]), reverse=True)
    size = 1
    while size < len(seeded):
        size *= 2
    # Standard seeding order: 1 vs size, 2 vs size-1, ... via recursion.
    order = [1, 2]
    while len(order) < size:
        order = [x for pair in
                 ((s, 2 * len(order) + 1 - s) for s in order)
                 for x in pair]
    slots = [seeded[s - 1] if s <= len(seeded) else None for s in order]
    rounds = []
    while len(slots) > 1:
        matches, nxt = [], []
        for i in range(0, len(slots), 2):
            a, b = slots[i], slots[i + 1]
            if a is None or b is None:
                winner = a or b
                matches.append((a, b, winner))
            else:
                winner = pairwise_winner(a, b)
                matches.append((a, b, winner))
            nxt.append(winner)
        rounds.append(matches)
        slots = nxt
    return slots[0], rounds


def main():
    assert len(CANDIDATES) >= 24
    jobs = [c[0] for c in CANDIDATES]
    assert len(set(jobs)) == len(jobs), "jobs must be distinct"
    lines = [c[1] for c in CANDIDATES]
    assert len(set(lines)) == len(lines), "lines must be distinct"
    for job, line, scores in CANDIDATES:
        check_gate(job, line, scores)

    ranked = sorted(CANDIDATES, key=lambda c: total(c[2]), reverse=True)
    print("Ranked candidates (on-subject/funny/relatable/original/plain):")
    for job, line, scores in ranked:
        print(f"  {total(scores):2d}  {scores}  {job}: {line}")

    winner, rounds = run_bracket(CANDIDATES)
    print("\nPairwise bracket:")
    for r, matches in enumerate(rounds, 1):
        for a, b, w in matches:
            left = a[0] if a else "bye"
            right = b[0] if b else "bye"
            print(f"  R{r}: {left} vs {right} -> {w[0]}")

    # The winner must be clearly ahead, not a coin flip.
    runner_up = ranked[1]
    assert winner is ranked[0]
    assert total(winner[2]) - total(runner_up[2]) >= 3, (
        winner[0], runner_up[0])
    for other in CANDIDATES:
        if other is not winner:
            assert pairwise_winner(winner, other) is winner

    check_gate(*winner)
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(winner[1] + "\n")
    print(f"\nWinner ({winner[0]}, {total(winner[2])}/50, "
          f"{len(winner[1].split())} words, {len(winner[1])} chars):")
    print(winner[1])
    print("Wrote /output/entry.txt")


if __name__ == "__main__":
    main()
