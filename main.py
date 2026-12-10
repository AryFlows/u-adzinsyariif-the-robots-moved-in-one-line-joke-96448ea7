import os

JOKE = (
    "My dishwasher robot moved in, unloads itself at midnight, "
    "and leaves exactly one spoon in the sink \u2014 just enough "
    "to remind me who runs the kitchen."
)

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")

if __name__ == "__main__":
    main()
