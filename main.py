from pathlib import Path

line = "You drool on my warm side, punch me flat at 3 a.m., then flip me for the cold side like I'm the one keeping you awake."
out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(line + "\n")
print(line)
