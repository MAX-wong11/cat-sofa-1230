"""One image: the cat who definitely didn't touch the sofa."""

import os
import shutil


def main():
    os.makedirs("/output", exist_ok=True)
    here = os.path.dirname(os.path.abspath(__file__))
    shutil.copyfile(os.path.join(here, "cat.jpg"), "/output/entry.png")


if __name__ == "__main__":
    main()
