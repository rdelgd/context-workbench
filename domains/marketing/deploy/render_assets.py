"""Render the Adora Metric View SQL or Genie Agent JSON for the dev target."""

import argparse
import json
from pathlib import Path
import re
import sys


ROOT = Path(__file__).resolve().parents[1]
UC_NAME = re.compile(r"[A-Za-z0-9_][A-Za-z0-9_-]*")
VOLUME_NAME = re.compile(r"/Volumes/(?:[A-Za-z0-9_][A-Za-z0-9_-]*/){2}[A-Za-z0-9_][A-Za-z0-9_-]*")


def identifier(value):
    parts = value.split(".")
    if len(parts) != 3 or not all(UC_NAME.fullmatch(part) for part in parts):
        raise argparse.ArgumentTypeError("Expected a three-part Unity Catalog identifier")
    return parts


def dev_identifier(value):
    parts = identifier(value)
    if parts[0] != "hawaii_dev":
        raise argparse.ArgumentTypeError("Expected an identifier in hawaii_dev")
    return parts


def volume_path(value):
    if not VOLUME_NAME.fullmatch(value) or value.split("/")[2] != "hawaii_dev":
        raise argparse.ArgumentTypeError("Expected /Volumes/hawaii_dev/<schema>/<volume>")
    return value


def sql_identifier(parts):
    return ".".join(f"`{part}`" for part in parts)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="asset", required=True)
    metric = commands.add_parser("metric-view")
    metric.add_argument("--metric-view", required=True, type=dev_identifier)
    metric.add_argument("--source", required=True, type=dev_identifier)
    agent = commands.add_parser("agent")
    agent.add_argument("--metric-view", required=True, type=dev_identifier)
    agent.add_argument("--volume", type=volume_path)
    args = parser.parse_args()

    if args.asset == "metric-view":
        if args.metric_view == args.source:
            parser.error("The Metric View and source must have different names")
        definition = (ROOT / "metric_views/adora-kpis.yaml").read_text(encoding="utf-8")
        definition = definition.replace("__ADORA_SOURCE__", sql_identifier(args.source))
        if not definition.endswith("\n"):
            definition += "\n"
        # Preserve the authored YAML indentation when embedding it in the DDL.
        rendered = (
            f"CREATE OR REPLACE VIEW {sql_identifier(args.metric_view)}\n"
            "WITH METRICS\n"
            "LANGUAGE YAML\n"
            "AS $$\n"
            f"{definition}"
            "$$;\n"
        )
    else:
        config = json.loads((ROOT / "genie_agents/adora.json").read_text())
        sources = config["data_sources"]
        sources["metric_views"][0]["identifier"] = ".".join(args.metric_view)
        if args.volume:
            sources["volumes"][0]["path"] = args.volume
        else:
            del sources["volumes"]
        rendered = json.dumps(config, indent=2) + "\n"
    sys.stdout.write(rendered)


if __name__ == "__main__":
    main()
