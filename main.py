import os

# Entry for the make.fun bounty "Sell a Comb to a Bald Man in One Line".
# One line, 127 characters: names the comb, gives a price ($2), and sells
# with total conviction — the joke is the mismatch itself, a comb pitched
# as the obvious tool for a head with nothing left to comb.
ENTRY = "For $2, this comb grooms your whole head in a single stroke — guaranteed to find every hair, even the ones that left years ago."

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY)

print(ENTRY)
