import json
import os
from collections import defaultdict

source_path = "source/digital-khatt-v2.json"
source_name = os.path.splitext(os.path.basename(source_path))[0]
output_dir = os.path.join("output", source_name)
os.makedirs(output_dir, exist_ok=True)

with open(source_path, encoding="utf-8") as f:
    data = json.load(f)

# Group words by surah -> ayah -> word (sorted)
surahs: dict[int, dict[int, list]] = defaultdict(lambda: defaultdict(list))

for word in data.values():
    surah = int(word["surah"])
    ayah = int(word["ayah"])
    surahs[surah][ayah].append(word)

for surah_num, ayahs in surahs.items():
    result = []
    for ayah_num in sorted(ayahs.keys()):
        words = sorted(ayahs[ayah_num], key=lambda w: int(w["word"]))
        result.append(words)

    filename = f"{surah_num:03d}.json"
    with open(os.path.join(output_dir, filename), "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False)

print(f"Done: {len(surahs)} surahs written to {output_dir}/")
