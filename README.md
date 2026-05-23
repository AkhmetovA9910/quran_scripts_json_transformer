# Quran Script Words JSON Transform

Transforms a flat Quran words JSON file into structured per-surah files.

## Input

A single JSON file in `source/` where each key is a location string `"surah:ayah:word"` and each value is a word object:

```json
{
  "1:1:1": { "id": 1, "surah": "1", "ayah": "1", "word": "1", "location": "1:1:1", "text": "بِسْمِ" },
  ...
}
```

## Output

`output/<source-filename>/001.json` … `114.json` — one file per surah.

Each file is an array of ayahs, where each ayah is an array of word objects:

```json
[
  [
    { "id": 1, "surah": "1", "ayah": "1", "word": "1", "text": "بِسْمِ" },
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
