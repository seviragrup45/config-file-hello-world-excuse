import os

LINE = "I didn't overengineer it — Hello World looked too confident alone, so 400 lines of config gave it imposter syndrome like the rest of us."

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
