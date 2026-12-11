# Context Layer Work Log 001

Source: [Context Layer Work Log 001](https://chatgpt.com/space/page_7aee2e2989f48191a083568bb1ed9247). Internal working notes; kept local.

## Transcription

Tausif's initial feedback on Marketing - Adora POC context layer build in dev workspace:

1.  Domains:  test the full CRUD capabilities and also the ability to create domains in batches.
2. Pages: are we able to use the full markdown formatting controls for the text and image content of pages and how will they be rendered in the Databricks workspace?
3. We need to reference our DVAA naming standards  and how assets are current named and organized inside of our Unity Catalog and think about what is the best hierarchy to represent the context layer? So for instance, should standalone schemas be created within a top level catalog so all assets related to the Servco context live in one place? or does it make more sense to embed contexts within existing business areas as represented by the existing catalog and schema hierarchy?
4. We need to add SQL examples to the marketing Adora genie agent POC.

Additional Tausif feedback after meeting with australia team to discuss their implementation of a context layer for their Spark data:

1.  Build out a full marketing Domain (we will likely need to reference any existing Marketing department documentation inside of Notion) and we will also need to start creating drafts of all the Marketing business areas and key priorities as best we can deduce them from the existing documentation in Notion
2. We will need to identify candidates for metric view build based on the KPIs that are either explicitly mentioned in Notion or implied by their various project priorities. The Adora POC already has some KPIs that we’ve codified in a metric view for that business area, but we will need to flesh that out more.

my thoughts:

-   Test relevant worklows as described in the repos .agents/skills
- Keep track of time spent working on the context layer pre-flight build and aim to have a realistic assessment using hourly estimates from the Marketing build for what time commitment will look like for other domains and business areas
- Ensure that reusable logic for global Servco enterprise adoption is identified and insights made shareable via the github repo - this will facilitate adoption with our Australian colleagues (Yvaine, Ellen and Jason)

## Review notes from drigo

**Suggested order:** Finish the Adora rebuild and capture the evidence. Use what it teaches us to decide which parts of the workflow to repeat for the rest of Marketing and for SPARK.

1. **Domains and Pages.** Reuse the disposable DEV lifecycle tests as the single-item baseline. For batch creation, rerun the same input and test one invalid entry to see what gets created, how errors are reported, and what needs cleanup. For Page formatting, try a small fixture with headings, a table, a link, and an image. Save both the API readback and a workspace screenshot. Test citations separately in a fresh owner conversation: a citation to a file in the managed volume does not demonstrate retrieval of a Unity Catalog Knowledge Page.

2. **Unity Catalog layout.** My preference is to keep data and metric views with their business owners and use the Domain and Pages to connect them. Before committing, compare that layout against one central context schema using the DVAA naming rules, grants, and one cross-domain example. Write down who would own each asset and who could change it in either layout. The 2025 DVAA Naming Standards and Best Practices says to group Databricks schemas by source or intended business stakeholder, with schema-level permissions in mind. That supports using a business-owned schema for Marketing’s governed metrics. The standard does not specify where Unity Catalog Domains, Pages, or Genie assets should live, so their placement still needs a separate decision. DVAA defines `semantic` objects as finalized, governed metrics built from primary data. Keep the raw-backed Adora POC under pilot naming and decide production naming once the primary source and ownership are agreed.

3. **Adora SQL examples.** Start with a November spend/CTR comparison as a positive case. Pair it with a campaign cost-per-lead question whose expected answer explains that campaign-level lead attribution is missing. Pin the input snapshot and date window, check the numbers with independent SQL, and record Agent accuracy separately from Page citation behavior.

4. **Marketing expansion and effort.** Pull candidate business areas and KPIs from existing documentation, but label inferred definitions and owners as provisional until Marketing confirms them. Run the relevant `.agents/skills` on the Adora rebuild and log hands-on time, blocked time, and rework separately by stage. Share the reusable templates and test cases for SPARK; keep Servco-specific notes out of the public repo.
