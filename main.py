# More present than me, by Friday.
import os.path

JOKE = (
    "I left my jacket on my chair to look busy on Monday; by Friday it had "
    "my parking spot, two direct reports, and a performance review: "
    "'more present than me.'"
)

os.makedirs("/output", exist_ok=True)
with open(os.path.join("/output", "entry.txt"), "w", encoding="utf-8") as fh:
    fh.write(JOKE)
