# AI agent's excuse for one more dependency: diplomatic envoy for warring peer deps
import os

LINE = "This package exists solely to negotiate a ceasefire between two transitive dependencies that hate each other's peer requirements"
output_dir = "/output"
file_path = output_dir + os.sep + "entry.txt"

os.makedirs(output_dir, exist_ok=True)
with open(file_path, "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
