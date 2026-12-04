from pathlib import Path
import re

seen = set()

for file in sorted(Path("./expediente-10").glob("*.png")):
    print(f"\n--- {file.name} ---")

    data = file.read_bytes()
    strings = re.findall(rb"[\x20-\x7e]{4,}", data)

    for s in strings:
        s = s.decode("ascii")

        if s not in seen:
            print(s)
            seen.add(s)

# nada interesante