"""The First $1,000 Playbook.

Writes a short, concrete plan for making $1,000 in the first week with an
AI agent to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Stdlib only. The plan must stay within the gate: 1 to 900 UTF-8 chars.
"""

import os

PLAYBOOK = (
    "Day 1: list 40 small Shopify pet-supply stores on BuiltWith (free tier, "
    "10k+ monthly visits). The agent drafts each owner a 3-line email naming "
    "one product shoppers keep abandoning in carts, offering a free 3-day "
    "abandoned-cart recovery trial. Day 2: send 20 emails; expect 4 replies "
    "and 2 trials. Half get ignored and one trial store quits, so send 20, "
    "not 5. The agent pulls each trial store's abandoned checkouts, writes "
    "personal recovery emails (first name, exact product, 10% code) and "
    "sends them through Klaviyo's free tier. Days 3-4: each trial recovers "
    "6-10 carts at a $42 average order = $250-$420 per store; screenshot the "
    "recovered revenue as proof. Day 5: charge $250 per store for a "
    "done-for-you recovery week; 4 stores = $1,000. Invoice on Stripe, 50% "
    "upfront ($500 lands day 5), balance on delivery day 7. Start cost: $0, "
    "free tiers only. First action today: build the 40-store list."
)


def main() -> None:
    text = PLAYBOOK.strip()
    chars = len(text)
    # Gate in RULES.txt: /output/entry.txt must be 1-900 UTF-8 characters.
    if not 1 <= chars <= 900:
        raise SystemExit(f"entry must be 1-900 characters, got {chars}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path} ({chars} characters)")


if __name__ == "__main__":
    main()
