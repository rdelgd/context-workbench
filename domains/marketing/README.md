# Adora Marketing context in dev

This directory holds the build inputs for DGTL-14738. The target is the Hawaii dev workspace (workspace ID `4192082222593323`), using the explicitly selected `hawaii-dev-workspace` profile. Record the Git revision, deployed IDs, effective permissions, and any manual steps with the build evidence.

## Target bindings

| Binding | Value or owner |
| --- | --- |
| Marketing Domain governed tag | `Marketing POC Dev` |
| Domain ID | `b0f2cf99-c777-4d99-bed5-b841317da14e` |
| Adora source | `hawaii_dev.adora.adora_poc_daily_metrics`, a provisional view over the approved dev raw table |
| Metric View destination | `hawaii_dev.adora.adora_poc_kpis` |
| SQL warehouse | Serverless Starter Warehouse, `eb5f4530df6e45b3` |
| Genie Agent | `01f1ef7eab2312d291a8aa5b1b4e338a` in Roberto's workspace folder |
| Adora document Volume | `/Volumes/hawaii_dev/context/managed__volume__context__marketing`; two KPI files present, [Agent retrieval evidence](volumes/README.md) |
| Marketing arms | Brand Marketing is named in the benchmark. Distribution and Retail are candidate labels from the data and need confirmation as organizational arms. |

The Domain and Adora Page were created and read back as drafts. The Dec 4 Adora Page readback matched Git and returned `pages/cdbeabc3-b9e9-4fcf-8383-8d9f3b2af5a4`. The three marketing-arm drafts are available in Git. Dev source discovery found raw and foreign copies of Adora. Roberto approved the raw-backed provisional view for the POC. [Genie source discovery](https://adb-4192082222593323.3.azuredatabricks.net/one/chat/threads/a9c35cbd5e48499ca4ea4d811859d017?o=4192082222593323)

## Prerequisites and manual steps

- Record the Git revision and confirm the Databricks CLI OAuth profile `hawaii-dev-workspace` resolves to workspace `4192082222593323`. Verify the effective identity with `databricks current-user me --profile hawaii-dev-workspace`. The build helpers use the Python standard library and the Databricks CLI.
- Confirm access to the approved dev source and SQL warehouse, the governed tag policy and Domain, and the target Unity Catalog objects and Genie Agent. For a clean target, obtain the governed tag policy and provision or rebind the managed Volume with the approved KPI documents before attaching it. [Volume inventory and retrieval evidence](volumes/README.md)
- Keep the POC Pages in draft and record the scope of the data team's `MANAGE PAGES` access. Use the workspace UI to inventory Page links added outside the build, since the API readback covers only link IDs in the receipt.
- On Windows, run the Python helpers with `python -X utf8` to decode Databricks CLI responses as UTF-8. For example, `python -X utf8 -B domains/marketing/deploy/relationships.py verify --profile hawaii-dev-workspace --receipt domains/marketing/deploy/relationships.dev.receipt.json` reads back the existing dev bindings.

## Build order

1. Resolve the bindings and check effective access. Use the approved Adora source to confirm the activity grain and the candidate columns against the [data analysis](../../.reffy/artifacts/adora_data_analysis_summary.md). Keep creative attributes out of the initial view until the join and format mapping are checked.
2. Create and update the draft Domain and Pages from Git with the rebuild command below. Keep them in draft state. The domain binds to an existing governed tag policy. For the lifecycle demo, use a separately provisioned disposable policy key if Databricks requires a distinct key per Domain.
3. Apply the [provisional source definition](sources/adora-poc-source.sql) and render SQL from the [canonical Metric View YAML](metric_views/adora-kpis.yaml) with `python3 domains/marketing/deploy/render_assets.py metric-view --metric-view "$ADORA_METRIC_VIEW" --source "$ADORA_SOURCE"`. Submit the rendered DDL through `databricks api post /api/2.0/sql/statements --profile hawaii-dev-workspace --json @statement.json`, with the unmodified rendered SQL in the JSON `statement` field and the warehouse ID in `warehouse_id`. The experimental query helper stripped YAML indentation on the first deploy. Use the [verification SQL](validation/validate-adora-poc-kpis.sql) to reconcile offline purchase cost by campaign, including spend on zero-purchase days.
4. Render [the Agent configuration](genie_agents/adora.json) with `python3 domains/marketing/deploy/render_assets.py agent --metric-view "$ADORA_METRIC_VIEW"`. Add `--volume "$ADORA_VOLUME"` when the approved documents are in a managed Volume. Use the rendered JSON with `databricks genie create-space` for a new Agent or `databricks genie update-space --serialized-space` for the recorded Agent ID. Read back the sources, then capture one cited retrieval from an approved document in Agent mode once the Volume is attached.
5. Apply and verify the [asset relationships](#asset-relationships). Keep the Page link IDs with the deployment evidence for read-only drift checks.
6. Record the artifact inventory, manual steps and entitlement checks, then run the [benchmark](benchmarks/questions.md) from the agreed key. Keep the B/C Agent configuration constant and record Page visibility and citations. If the confirmed dev surface cannot use the draft Pages, document the gap before enabling any broader visibility.

## Asset relationships

The Adora POC must prove that the build can set and verify the relationships from Git. The intended dev connections are:

- The `Marketing POC Dev` governed tag places `hawaii_dev.adora.adora_poc_kpis` and the Adora Genie Agent in the Marketing Domain. Apply the tag directly to each asset to keep the backing view and raw table out of the Domain.
- The Adora Page lists the Metric View and the Adora Genie Agent under **Related Assets**. The Page Asset Link API accepted the Metric View as a Unity Catalog asset and returned its fully qualified name on readback.
- The Adora Genie Agent uses the Metric View and the managed Marketing Volume. Read back both in the Agent configuration and verify document retrieval separately with a file citation.

On Dec 4, a read-only check found both Domain tags missing. The first apply created both tags and both Page links. A second apply returned the same Page link IDs, and the independent readback verified all five checks. A read-only test using a nonexistent Page link ID flagged that relationship. The tag was absent from the parent catalog and schema, the backing view, and the raw table. [Dev bindings](deploy/relationships.dev.json) · [Page link receipt](deploy/relationships.dev.receipt.json)

```sh
python3 -B domains/marketing/deploy/relationships.py apply \
  --profile hawaii-dev-workspace > adora-relationships-receipt.json

python3 -B domains/marketing/deploy/relationships.py verify \
  --profile hawaii-dev-workspace --receipt adora-relationships-receipt.json
```

For a fresh dev rebuild, supply `--bindings` with the new Domain, Page, Agent and other target identifiers. Keep the apply receipt for that deployment. Verify checks the managed Page links by resource ID because the public Page Asset Link API does not list all links. An inventory of extra links added in the UI still requires UI evidence. [Domain asset assignment](https://learn.microsoft.com/en-us/azure/databricks/uc-semantics/domains#assign-assets-to-a-domain) · [Page Asset Link API](https://docs.databricks.com/api/knowledge/v1/asset-link)

## Drift protection

Record the Git revision and deployed IDs. After deployment and before running the benchmark, read back the Domain and Pages, the Metric View definition, and the Genie Agent configuration. Compare the authored fields with the corresponding Git definitions and target bindings. Keep any differences and their disposition with the build evidence. Review an out-of-band change before recording it in Git or restoring the reviewed definition in Databricks. Verify that `MANAGE PAGES` on the Marketing Domain is restricted to the data team. [Friday readout](../../.reffy/artifacts/Marketing_POC_Friday_Readout_v2.md#drift-protection)

## Domain and Page commands

```sh
python3 domains/marketing/deploy/domain_pages.py \
  --profile hawaii-dev-workspace --tag-key "$ADORA_DEV_TAG" \
  rebuild --domain-id "$ADORA_DEV_DOMAIN_ID"

python3 domains/marketing/deploy/domain_pages.py \
  --profile hawaii-dev-workspace --tag-key "$ADORA_DEMO_TAG" lifecycle
```

Save the JSON Lines output with the build or demo evidence. Use `lifecycle --domain-only` to verify Domain operations while Pages are unavailable. The full demo prints a new disposable Domain ID before creation and the Page ID after creation. If a run stops partway through, use those emitted IDs to inspect the state and remove the demo Page before its Domain. The script leaves tag policies in place.

See the [ReffySpec change](../../.reffy/reffyspec/changes/build-adora-marketing-context-poc/proposal.md) for acceptance criteria and the [build issues log](../../.reffy/artifacts/Marketing_POC_Friday_Readout_v2.md#9-build-issues-and-resolutions) for observed errors, admin actions, and verified resolutions.
