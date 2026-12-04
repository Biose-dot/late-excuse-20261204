import os

# One-sentence entry (126 chars, well under the 199-char limit).
# The specific 8:03 timestamp anchors the absurd goose chase in mundane detail.
ENTRY = "I was late because a goose stole my car keys at 8:03, led police on a low-speed chase, and now I'm legally its getaway driver."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass

if __name__ == "__main__":
    main()
