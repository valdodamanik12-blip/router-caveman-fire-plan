"""Write one funny sentence: the backup plan for when the Wi-Fi dies.

Candidates considered while drafting:
- a candlelit family meeting that elects the router president
- declaring the house a medieval village with a message-carrying brother
- opening the ancient Book of Offline and rediscovering a funny sister
- gathering round the router like cavemen round a fire (chosen: the most
  visual, specific, and repeatable image, with a forgiving punchline)
"""

import os

SENTENCE = (
    "When the Wi-Fi dies, we gather round the router like cavemen round "
    "a fire, taking turns unplugging it and whispering, "
    "'One more blink and all is forgiven.'"
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(SENTENCE)


if __name__ == "__main__":
    main()
