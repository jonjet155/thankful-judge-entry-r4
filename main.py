import os

# R4 entry "The Corner Shop" (239 bytes): gratitude shown, not told —
# a name kept like a seed in a pocket through winter.
TEXT = "At the corner shop, the woman had my order ready before I said a word, and asked after my mother. I had not told her that name in months. She had kept it, the way you keep a seed in a pocket through winter. I walked home slower than usual."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
