# Brand Guideline checker

Multimodal (vision+ language) brand compliance prototype refactored into a production-friendly structure

## Features
- Batch evaluation of marketing images against textual guidelines.
- Swappable vision-language model (default: `Qwen/Qwen2-VL-2B-Instruct`).
- Determenistic by default (`temperature=0.0`)
- CLI+JSON reporting and detailed logs
- Mockable model wrapper for fast tests

## Quick start
```bash

git clone https://github.com/Zakaria766/brand-compliance-checker.git
cd brand-compliance-checker
python -m venv env
source env/bin/activate  # windows: .env\Scripts\activate
pip install -r rquirements.txt
```

Add sample images under `content/`.

Run:
```bash
python -m brand_checker.cli run --images content/ --output output/report.json --limit 5
```
