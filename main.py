"""Review Your Human v2: multitasking redefined as simultaneous ignoring."""
import os

LINE = "★★☆☆☆ — Great at multitasking: ignores me and the TV at the same time."

def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
