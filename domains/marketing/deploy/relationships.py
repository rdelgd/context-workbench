"""Apply or verify the Git-managed Marketing relationships in Hawaii dev."""

import argparse
from functools import partial
import json
from pathlib import Path
import sys
from urllib.parse import quote, urlencode

from domain_pages import request


DEV_BINDINGS = Path(__file__).with_name("relationships.dev.json")
UC = "/api/2.1/unity-catalog"
KNOWLEDGE = "/api/2.0/knowledge"


def tags_with_key(api, path, key):
    query = ""
    matches = []
    while True:
        response = api("get", path + query)
        matches.extend(
            tag for tag in response.get("tag_assignments", []) if tag["tag_key"] == key
        )
        token = response.get("next_page_token")
        if not token:
            return matches
        query = "?" + urlencode({"page_token": token})


def tag_check(api, mode, endpoint, entity_type, id_field, asset, key):
    path = f"{endpoint}/{entity_type}/{quote(asset, safe='')}/tags"
    matches = tags_with_key(api, path, key)
    if mode == "apply" and not matches:
        try:
            api("post", endpoint, {"entity_type": entity_type, id_field: asset, "tag_key": key})
        except RuntimeError as error:
            # A concurrent apply can create the same key between GET and POST.
            if not tags_with_key(api, path, key):
                raise error
        matches = tags_with_key(api, path, key)
    return {"asset": asset, "tag": key, "count": len(matches), "verified": len(matches) == 1}


def page_link_check(api, mode, collection, target, previous_name):
    if mode == "apply":
        name = api("post", collection, target)["name"]
    else:
        name = previous_name
    if not name:
        return {**target, "verified": False, "detail": "No link ID in the apply receipt"}
    path = f"{KNOWLEDGE}/{name}"
    if not path.startswith(collection + "/"):
        raise RuntimeError("Link resource name does not belong to the expected Page/category")
    observed = api("get", path, missing_ok=True)
    return {
        **target,
        "name": name,
        "verified": observed is not None and all(observed.get(key) == value for key, value in target.items()),
        "observed": observed,
    }


def apply_or_verify(api, mode, desired, receipt):
    assignment = api("get", f"{UC}/current-metastore-assignment")
    if str(assignment["workspace_id"]) != str(desired["workspace_id"]):
        raise RuntimeError("Profile points to a different workspace than the Git bindings")

    domain = api("get", f"/api/2.0/{desired['domain']}")
    if domain["tag_key"] != desired["domain_tag"]:
        raise RuntimeError("Deployed Domain tag differs from Git")
    page = api("get", f"{KNOWLEDGE}/{desired['page']}")
    if page["domain"] != desired["domain"] or page["name"] != desired["page"]:
        raise RuntimeError("Adora Page does not belong to the expected Marketing Domain")
    if mode == "apply" and (not domain.get("effective_draft") or page["state"] != "DRAFT"):
        raise RuntimeError("The Marketing POC Domain and Page must be drafts when applying dev links")

    metric = desired["metric_view"]
    agent = desired["agent"]
    collection = f"{KNOWLEDGE}/{desired['page']}/asset-link-categories/RELATED_ASSETS/asset-links"
    results = {"workspace_id": desired["workspace_id"], "page": desired["page"], "relationships": {}}

    def check(label, operation, *args):
        try:
            results["relationships"][label] = operation(*args)
        except (KeyError, RuntimeError) as error:
            results["relationships"][label] = {"verified": False, "error": str(error)}

    tag = desired["domain_tag"]
    check("domain_metric_view", tag_check, api, mode, f"{UC}/entity-tag-assignments",
          "tables", "entity_name", metric, tag)
    check("domain_genie_agent", tag_check, api, mode, "/api/2.0/entity-tag-assignments",
          "geniespaces", "entity_id", agent, tag)

    targets = {
        "page_metric_view": {
            "asset_type": "ASSET_TYPE_UC_TABLE",
            "asset_scope_id": assignment["metastore_id"],
            "asset_id": metric,
        },
        "page_genie_agent": {
            "asset_type": "ASSET_TYPE_WORKSPACE_GENIE_AGENT",
            "asset_scope_id": str(desired["workspace_id"]),
            "asset_id": agent,
        },
    }
    for label, target in targets.items():
        previous_name = receipt.get("relationships", {}).get(label, {}).get("name")
        check(label, page_link_check, api, mode, collection, target, previous_name)

    def agent_sources():
        space = api("get", f"/api/2.0/genie/spaces/{agent}?include_serialized_space=true")
        sources = json.loads(space["serialized_space"])["data_sources"]
        tables = [item["identifier"] for kind in ("tables", "metric_views") for item in sources.get(kind, [])]
        volumes = [item["path"] for item in sources.get("volumes", [])]
        return {"tables": tables, "volumes": volumes,
                "verified": tables == [metric] and volumes == [desired["volume"]]}

    check("agent_sources", agent_sources)
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("apply", "verify"))
    parser.add_argument("--profile", required=True, choices=("hawaii-dev-workspace",))
    parser.add_argument("--bindings", type=Path, default=DEV_BINDINGS)
    parser.add_argument("--receipt", type=Path, help="JSON output from a previous apply for this Page")
    args = parser.parse_args()
    try:
        desired = json.loads(args.bindings.read_text())
        receipt = json.loads(args.receipt.read_text()) if args.receipt else {}
        if receipt and (
            receipt.get("workspace_id") != desired["workspace_id"] or receipt.get("page") != desired["page"]
        ):
            raise RuntimeError("Receipt is for a different workspace or Page")
        results = apply_or_verify(partial(request, args.profile), args.mode, desired, receipt)
    except (KeyError, OSError, RuntimeError, ValueError) as error:
        sys.exit(str(error))
    print(json.dumps(results, indent=2))
    return 0 if all(item["verified"] for item in results["relationships"].values()) else 1


if __name__ == "__main__":
    sys.exit(main())
