from __future__ import annotations
import argparse, json, re
from pathlib import Path
VAR = re.compile(r"{{\\s*([a-zA-Z_][a-zA-Z0-9_]*)\\s*}}")
def variables(template: str) -> list[str]:
    return sorted(set(VAR.findall(template)))
def render(template: str, values: dict[str, str]) -> str:
    required = set(variables(template)); missing = sorted(required - values.keys())
    if missing: raise ValueError("Missing variables: " + ", ".join(missing))
    return VAR.sub(lambda m: values[m.group(1)], template)
def lint(template: str) -> dict:
    return {"variables": variables(template), "empty": not bool(template.strip()), "very_long": len(template) > 12000, "character_count": len(template)}
def save_prompt(name: str, template: str, registry: Path) -> None:
    if not re.fullmatch(r"[a-z0-9][a-z0-9_-]{1,63}", name): raise ValueError("Use a 2-64 character lowercase slug")
    data = json.loads(registry.read_text()) if registry.exists() else {}
    versions = data.setdefault(name, [])
    versions.append({"version": len(versions)+1, "template": template})
    registry.write_text(json.dumps(data, indent=2) + "\\n")
def main() -> None:
    p=argparse.ArgumentParser(description="Manage prompt templates locally")
    sub=p.add_subparsers(dest="cmd", required=True)
    r=sub.add_parser("render"); r.add_argument("file"); r.add_argument("--var", action="append", default=[])
    l=sub.add_parser("lint"); l.add_argument("file")
    s=sub.add_parser("save"); s.add_argument("name"); s.add_argument("file"); s.add_argument("--registry", default="prompts.json")
    a=p.parse_args(); template=Path(a.file).read_text(encoding="utf-8")
    if a.cmd=="render":
        vals={}
        for item in a.var:
            if "=" not in item: p.error("--var must be key=value")
            k,v=item.split("=",1); vals[k]=v
        print(render(template, vals))
    elif a.cmd=="lint": print(json.dumps(lint(template), indent=2))
    else: save_prompt(a.name, template, Path(a.registry)); print("Saved prompt version.")
if __name__ == "__main__": main()
