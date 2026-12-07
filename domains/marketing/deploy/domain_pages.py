"""Rebuild draft Marketing context or demonstrate its lifecycle in Hawaii dev."""

import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import urlencode
from uuid import UUID, uuid4


ROOT = Path(__file__).resolve().parents[1]
PAGES = "/api/2.0/knowledge/pages"
DOMAINS = "/api/2.0/domains"


def request(profile, method, path, body=None, missing_ok=False):
    command = ["databricks", "api", method, path, "--profile", profile, "--output", "json"]
    if body is not None:
        command.extend(["--json", json.dumps(body)])
    result = subprocess.run(command, text=True, capture_output=True, check=False)
    if result.returncode:
        if missing_ok and re.search(
            r"\b(?:NOT_FOUND|RESOURCE_DOES_NOT_EXIST|404 Not Found|Domain not found|Page not found|"
            r"Knowledge page with id '[^']+' does not exist in account)\b",
            result.stderr,
            re.IGNORECASE,
        ):
            return None
        raise RuntimeError(f"{method.upper()} {path}: {result.stderr.strip()}")
    return json.loads(result.stdout) if result.stdout.strip() else {}


def record(event, state):
    print(json.dumps({"event": event, "state": state}), flush=True)


def page_input(path, domain_name):
    heading, _, body = path.read_text().partition("\n")
    return {
        "domain": domain_name,
        "display_name": heading.removeprefix("# "),
        "body": body.strip(),
        "state": "DRAFT",
    }


def create_page(profile, page, request_id):
    query = urlencode({"request_id": request_id})
    return request(profile, "post", f"{PAGES}?{query}", page)


def patch(profile, path, fields, body):
    query = urlencode({"update_mask": ",".join(fields)})
    return request(profile, "patch", f"{path}?{query}", body)


def draft_domain(profile, domain_id, tag_key):
    desired = json.loads((ROOT / "domain/marketing.json").read_text())
    desired["tag_key"] = tag_key
    path = f"{DOMAINS}/{domain_id}"
    before = request(profile, "get", path, missing_ok=True)
    record("domain.before", before)
    if before is None:
        query = urlencode({"domain_id": domain_id})
        request(profile, "post", f"{DOMAINS}?{query}", desired)
    else:
        if before.get("tag_key") != tag_key or before.get("effective_draft") is not True:
            raise RuntimeError(f"Refusing to modify {path}: tag or draft state differs")
        fields = [key for key in ("subtitle", "description") if before.get(key) != desired[key]]
        if fields:
            body = {key: desired[key] for key in fields}
            body.update(name=before["name"], tag_key=tag_key)
            patch(profile, path, fields, body)
    after = request(profile, "get", path)
    record("domain.after", after)
    return after


def rebuild(profile, domain_id, tag_key):
    domain = draft_domain(profile, domain_id, tag_key)
    for source in sorted((ROOT / "pages").glob("*.md")):
        desired = page_input(source, domain["name"])
        # The REST API requires a UUIDv4. Keep it stable per Domain and file for retries.
        seed = f"context-workbench/{domain['name']}/{source.name}".encode()
        request_id = UUID(bytes=hashlib.sha256(seed).digest()[:16], version=4)
        before = create_page(profile, desired, request_id)
        path = f"/api/2.0/knowledge/{before['name']}"
        record("page.create_or_existing", before)
        if before.get("domain") != desired["domain"] or before.get("state") != "DRAFT":
            raise RuntimeError(f"Refusing to modify {path}: Domain or draft state differs")
        fields = [key for key in ("display_name", "body") if before.get(key) != desired[key]]
        if fields:
            body = {key: desired[key] for key in fields}
            body["name"] = before["name"]
            patch(profile, path, fields, body)
        record("page.after", request(profile, "get", path))


def lifecycle(profile, tag_key, domain_only):
    domain_id = f"adora-demo-{uuid4()}"
    domain_path = f"{DOMAINS}/{domain_id}"
    record("demo.domain_id", domain_id)
    domain = draft_domain(profile, domain_id, tag_key)
    domain_description = "Disposable dev lifecycle demo. Description updated through REST."
    patch(profile, domain_path, ["description"], {
        "name": domain["name"], "tag_key": tag_key, "description": domain_description
    })
    updated_domain = request(profile, "get", domain_path)
    record("domain.after_patch", updated_domain)
    if (
        updated_domain.get("description") != domain_description
        or updated_domain.get("subtitle") != domain["subtitle"]
    ):
        raise RuntimeError("Domain PATCH did not preserve the subtitle or update the description")

    if not domain_only:
        lifecycle_page(profile, domain["name"])
    request(profile, "delete", domain_path)
    after_delete = request(profile, "get", domain_path, missing_ok=True)
    record("domain.after_delete", after_delete)
    if after_delete is not None:
        raise RuntimeError(f"{domain_path} still exists after DELETE")


def lifecycle_page(profile, domain_name):
    page = page_input(ROOT / "pages/adora.md", domain_name)
    page["display_name"] = "Disposable Adora lifecycle demo"
    record("page.before_create", None)
    created = create_page(profile, page, uuid4())
    page_path = f"/api/2.0/knowledge/{created['name']}"
    before = request(profile, "get", page_path)
    record("page.after_create", before)

    page_description = "Disposable dev lifecycle demo. Page description updated through REST."
    patch(profile, page_path, ["description"], {
        "name": before["name"], "description": page_description
    })
    updated_page = request(profile, "get", page_path)
    record("page.after_patch", updated_page)
    if (
        updated_page.get("description") != page_description
        or updated_page.get("body") != before["body"]
    ):
        raise RuntimeError("PATCH evidence does not match the expected incremental updates")

    request(profile, "delete", page_path)
    after_delete = request(profile, "get", page_path, missing_ok=True)
    record("page.after_delete", after_delete)
    if after_delete is not None:
        raise RuntimeError(f"{page_path} still exists after DELETE")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profile", required=True, choices=["hawaii-dev-workspace"])
    parser.add_argument("--tag-key", required=True, help="Existing governed tag for this dev scope")
    commands = parser.add_subparsers(dest="action", required=True)
    rebuild_parser = commands.add_parser("rebuild")
    rebuild_parser.add_argument("--domain-id", required=True, type=UUID)
    lifecycle_parser = commands.add_parser("lifecycle")
    lifecycle_parser.add_argument("--domain-only", action="store_true")
    args = parser.parse_args()
    try:
        if args.action == "rebuild":
            rebuild(args.profile, args.domain_id, args.tag_key)
        else:
            lifecycle(args.profile, args.tag_key, args.domain_only)
    except (OSError, RuntimeError, ValueError) as error:
        sys.exit(str(error))


if __name__ == "__main__":
    main()
