# Quran Script Words JSON Transform

Merges multiple flat Quran words JSON files into structured per-surah files.

## Input

Multiple JSON files in `source/`, each with a different script. Every file uses the same keys — a location string `"surah:ayah:word"` — and each value is a word object:

```json
{
  "1:1:1": { "id": 1, "surah": "1", "ayah": "1", "word": "1", "location": "1:1:1", "text": "بِسْمِ" },
  ...
}
```

Currently merged sources:

- `source/digital-khatt-v2.json` → `text_digital_khatt`
- `source/qpc-hafs-word-by-word.json` → `text_qpc_hafs`

## Output

`output/001.json` … `114.json` — one file per surah.

Each file is an array of ayahs, where each ayah is an array of word objects. The per-source `text` is merged into one field per source (`null` if a word is missing from that source):

```json
[
  [
    { "id": 1, "surah": "1", "ayah": "1", "word": "1", "text_digital_khatt": "بِسْمِ", "text_qpc_hafs": "بِسۡمِ" },
    ...
  ],
  ...
]
```

## Usage

```bash
python3 transform.py
```

## Data source

Quran script data is sourced from [Tarteel QUL Resources](https://qul.tarteel.ai/resources).
