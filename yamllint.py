import argparse
import json
import sys
import tomllib

def validate_and_convert(text: str, fmt: str = "json") -> dict:
    if fmt == "json":
        return json.loads(text)
    if fmt == "toml":
        return tomllib.loads(text)
    raise ValueError(f"Unsupported format: {fmt}")

def main():
    p = argparse.ArgumentParser(description="Validate and convert JSON/TOML configs offline.")
    p.add_argument("file")
    p.add_argument("--from", dest="src_fmt", choices=["json", "toml"], default="json")
    args = p.parse_args()
    with open(args.file, "r", encoding="utf-8") as f:
        data = validate_and_convert(f.read(), args.src_fmt)
    print(json.dumps(data, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    sys.exit(main())
