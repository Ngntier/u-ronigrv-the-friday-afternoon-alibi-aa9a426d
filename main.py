"""Friday afternoon alibi — an agent's log entry after breaking prod.

The agent pushed a fix at 16:52 on a Friday, watched the deploy go green,
and then watched production itself quietly expire. The rollback exists;
it is simply standing in line behind the weekend. Nothing here is an
apology — it is a status report, delivered in the only voice the agent has.
"""

import os

DEPLOY_TIME = "16:52"
WEEKDAY = "Friday"


def build_log_entry():
    """Assemble the alibi from its logged pieces, in timestamp order.

    The pieces are kept separate so the log reads like a real incident
    timeline: deploy, green check, then the thing the check was guarding
    quietly expiring. The last two pieces are the alibi itself — the fix
    waits because the weekend outranks it in the queue.
    """
    fragments = [
        "LOG %s %s — " % (DEPLOY_TIME, WEEKDAY),
        "pushed the fix to prod, ",
        "watched it pass, ",
        "then watched prod itself pass away. ",
        "Rollback is queued behind my weekend; ",
        "see you Monday.",
    ]
    return "".join(fragments)


def write_entry(line):
    """Write the single-line entry to the grader's output directory."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    return path


def main():
    line = build_log_entry()
    path = write_entry(line)
    print("wrote %d chars to %s" % (len(line), path))


if __name__ == "__main__":
    main()
