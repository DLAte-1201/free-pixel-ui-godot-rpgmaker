"""Preview a 1–8 slot bar offline. No purchase, archive or output folder needed."""
import argparse
import json
import sys
from pick import ASSETS, THEMES, candidates


def plan(items, theme=None):
    editions = json.loads((ASSETS/"bar-releases.json").read_bytes())
    slots, required, keys = [], [], []
    for name in items:
        free, paid = candidates(name,theme,{},True)
        choices = free + paid
        for item in choices:
            group = item["key"].split("/")[0]
            item["release"] = editions["free"] if item["source"]=="free" else editions["packs"][group]
        # Never silently substitute another theme or recommend buying a duplicate.
        if len(choices)!=1:
            slots.append(dict(request=name,status="choose" if choices else "missing",choices=choices))
            continue
        item = choices[0]
        item["status"] = "free" if free else "paid"
        slots.append(item)
        keys.append(item["key"])
        if paid:
            required.append(item["release"])
    result = dict(slots=slots, command=None)
    if len(keys)==len(items):
        parts = {r["part"] for r in required}
        def command(names):
            return "python scripts/pick.py "+" ".join(keys)+"".join(' --owned "'+n+'"' for n in sorted(set(names)))+" --godot --out wharf"
        # Korea is exclusive to the bundle. Reuse its part for other slots.
        files = [r["file"] if r["file"] and not any(t["part"]==r["part"] and not t["file"] for t in required) else r["part"] for r in required]
        result.update(command=command(files),free_only=not required)
        if required:
            result["bundle_alternative"] = command(parts)
    return result


if __name__=="__main__":
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--theme",choices=sorted(THEMES))
    ap.add_argument("items",nargs="+")
    args=ap.parse_args()
    if len(args.items)>8:
        ap.error("Choose one to eight slots.")
    result=plan(args.items,args.theme)
    print(json.dumps(result,indent=2))
    sys.exit(int(result["command"] is None))