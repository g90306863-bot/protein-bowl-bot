import os

ENTRY = 'Stir Greek yogurt, cottage cheese, peanut butter, honey and cinnamon until thick; crown with banana coins, crushed peanuts and salt—38g protein, 4 minutes.'

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
