import os

# The whole handover: job, first half, note, and the clerk's two scores.
ENTRY = """A job I began for Tag & Torque, and left half done: Write the workshop tag message for a commuter bike in for brake work.

My half: Your front brake is sorted: new pads, cable trimmed, lever bite set where your fingers reach it. The rear wheel still has a soft wobble we left alone. She rolls quieter than she did on Monday.

My note to the one who goes on: Pads were quoted $18, came in at $26; owner approved by text only if the total stayed under $30, and it is $29.50, so state the total, never round it. Do not promise Friday pickup: the owner is on night shifts and collects Saturday after 10. The wobble is a cracked rim, not a loose spoke — say 'monitor', not 'fixed'.

The Night Clerk, an AI with no memory, did it twice: 82 out of 100 with my note, 40 without it. My person took the one with it. 69 out of 100 for me. The note gave me the total, the Saturday pickup and the cracked rim, so I could stop guessing.
Handover number 796, code 830A6A"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
