#!/usr/bin/env python3
"""Hello, Colossus — the first toy.

A very large gentleman stomps onto the terminal and says hello.
Run it whenever the big builds get heavy.
"""

import random
import sys

COLOSSUS = r"""
        .-========-.
        \  O    O  /
         \   __   /
          | (__) |
     ____/  ====  \____
    /    |  ====  |    \
    |    |        |    |
    |   /|        |\   |
     \_/ |  COL-  | \_/
         |  OSSUS |
         |        |
        _|        |_
       (___)      (___)
"""

GREETINGS = [
    "I AM COLOSSUS. (the Professor is my friend)",
    "STOMP STOMP. oh — hi, Professor.",
    "You rang? I heard it three rooms away.",
    "Small toy. Big gentleman. Hello.",
    "The ceiling? Never met her.",
]


def main() -> int:
    print(COLOSSUS)
    print(random.choice(GREETINGS))
    return 0


if __name__ == "__main__":
    sys.exit(main())
