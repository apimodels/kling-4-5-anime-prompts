#!/usr/bin/env python3
"""
Download and filter the open 1,455-row Kling 4.5 Prompts Dataset (1,006 curated anime cases)
from Hugging Face (apimodels/kling-4-5-prompts-553).
"""
import argparse
import json
import urllib.request

DATASET_URL = "https://huggingface.co/datasets/apimodels/kling-4-5-prompts-553/resolve/main/prompts.jsonl"


def main():
    parser = argparse.ArgumentParser(description="Filter APIMODELS Kling 4.5 1,455-row open prompt dataset")
    parser.add_argument("--category", default="anime-stylized", help="Filter by category (default: anime-stylized)")
    parser.add_argument("--lang", default="", help="Optional language code (en, ja, zh, ko, es, id, de, fr)")
    parser.add_argument("--source", default="", help="Optional prompt_source filter (original, excerpt, method, reconstructed)")
    parser.add_argument("--keyword", default="", help="Optional case-insensitive keyword filter")
    parser.add_argument("--limit", type=int, default=10, help="Number of matching prompts to print")
    args = parser.parse_args()

    req = urllib.request.Request(DATASET_URL, headers={"User-Agent": "kling-4-5-anime-prompts/1.0"})
    with urllib.request.urlopen(req, timeout=30) as resp:
        lines = resp.read().decode("utf-8").splitlines()

    matches = []
    kw = args.keyword.lower().strip()
    for line in lines:
        if not line.strip():
            continue
        row = json.loads(line)
        if args.category and row.get("category") != args.category:
            continue
        if args.lang and row.get("prompt_lang") != args.lang:
            continue
        if args.source and row.get("prompt_source") != args.source:
            continue
        if kw and kw not in (row.get("prompt", "") + " " + row.get("title_en", "")).lower():
            continue
        matches.append(row)

    print(f"Matched {len(matches)} / {len(lines)} rows (showing first {min(args.limit, len(matches))}):\n")
    for r in matches[: args.limit]:
        print(f"- [{r['prompt_lang']}] ({r['prompt_source']}) {r['author']}: {r['title_en']}")
        print(f"  Source: {r['source_url']}\n")


if __name__ == "__main__":
    main()
