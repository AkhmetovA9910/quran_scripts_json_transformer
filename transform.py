import json
import os
from collections import defaultdict

sources = {
    "text_digital_khatt": "source/digital-khatt-v2.json",
    "text_qpc_hafs": "source/qpc-hafs-word-by-word.json",
}
output_dir = "output"
os.makedirs(output_dir, exist_ok=True)

# Load every source file, keyed by location
loaded = {}
for field, path in sources.items():
    with open(path, encoding="utf-8") as f:
        loaded[field] = json.load(f)

# Group words by surah -> ayah -> word, merging the text from each source
surahs: dict[int, dict[int, dict[int, dict]]] = defaultdict(
    lambda: defaultdict(dict)
)

# Use the first source as the base for the location set and metadata
base_field = next(iter(sources))
for location, base_word in loaded[base_field].items():
    surah = int(base_word["surah"])
    ayah = int(base_word["ayah"])
    word_num = int(base_word["word"])

    word = {
        "id": base_word["id"],
        "surah": base_word["surah"],
        "ayah": base_word["ayah"],
        "word": base_word["word"],
    }
    for field in sources:
        src_word = loaded[field].get(location)
        word[field] = src_word["text"] if src_word else None

    surahs[surah][ayah][word_num] = word

for surah_num, ayahs in surahs.items():
    result = []
    for ayah_num in sorted(ayahs.keys()):
        words = [ayahs[ayah_num][w] for w in sorted(ayahs[ayah_num].keys())]
        result.append(words)

    filename = f"{surah_num:03d}.json"
    with open(os.path.join(output_dir, filename), "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False)

print(f"Done: {len(surahs)} surahs written to {output_dir}/")
