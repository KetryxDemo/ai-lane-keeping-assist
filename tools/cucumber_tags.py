"""Write scenario tags in the Cucumber JSON report with their leading '@' (pytest-bdd drops it)."""
import json
import sys

path = sys.argv[1]
report = json.load(open(path))
for feature in report:
    for element in feature.get("elements", []):
        for tag in element.get("tags", []):
            if not tag["name"].startswith("@"):
                tag["name"] = "@" + tag["name"]
    for tag in feature.get("tags", []):
        if not tag["name"].startswith("@"):
            tag["name"] = "@" + tag["name"]
json.dump(report, open(path, "w"), indent=1)
