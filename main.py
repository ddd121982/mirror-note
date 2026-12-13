import os

# The Funniest One-Line Note You'd Stick on a Bathroom Mirror:
# one short note a real person would stick on the mirror for someone
# they care about. Voice: a partner who knows you too well to let
# a rushed morning pass without a nudge. Funny on the first read,
# warm underneath: late and loved in the same breath, then a concrete
# detail only someone who lives with you would notice (mismatched
# socks), and it ends on an action, not a verdict: Go anyway.
# 61 characters, one line, readable at a glance. No list, no slogan,
# no greeting-card template: three short beats, then the push out
# the door.
LINE = "You're late. You're loved. Your socks don't match. Go anyway."

def main():
    # The gate requires 1 to 140 characters, not only whitespace.
    text = LINE.strip()
    assert 1 <= len(text) <= 140, f"line must be 1-140 chars, got {len(text)}"
    out_path = "/output/entry.txt"
    # For local testing, fall back to ./output/entry.txt if /output is not writable
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(text)

if __name__ == "__main__":
    main()
