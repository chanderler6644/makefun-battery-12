# One-line entry: the funniest excuse from a phone battery at 12 percent.
import os

ENTRY = "At 12% I dimmed your screen, killed your apps and guarded your boarding pass — I will not spend my last breath filming your cat in 4K."

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
print(ENTRY)  # also shown on stdout
