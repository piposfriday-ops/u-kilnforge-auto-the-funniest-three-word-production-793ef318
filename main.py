"""A three-word production outage alert, for the make.fun bounty."""

import os

ALERT = "Pager says hi (someone deployed on Friday and the rollback just filed for PTO)."


def fire():
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as page:
        page.write(ALERT)


if __name__ == "__main__":
    fire()
