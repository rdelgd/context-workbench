# Adora document Volume

The managed dev Volume is `/Volumes/hawaii_dev/context/managed__volume__context__marketing`. The December 3 inventory contains two files.

- `Adora → Servco KPI Calculations.md`
- `Adora → Servco KPI Calculations.pdf`

The original Agent configuration update saved the Volume binding and returned `VOLUME_INDEX_FEATURE_PREVIEW_NOT_ENABLED`. The Dec 3 Agent-mode probe completed without a file citation (`01f1ef7fe64b13bb991bbeafb7c7b4f4`).

On Dec 4, the Genie API returned the managed Volume in the Agent configuration. The probe identity owned the Volume and successfully read the KPI Markdown file directly. The first Agent-mode search returned `SOURCE_UNAVAILABLE` (`01f1f04153e21ac7ae59af5431dc79b5`). Databricks accepted a retry with the existing Agent configuration. Six further searches reported the source unavailable and returned no citation. The last conversation was `01f1f0421c5617108b40ea43c0253e9a`.

A later Dec 4 retry in a fresh Agent-mode conversation (`01f1f042dade10238f9c441b792bd665`) again reported the source unavailable and returned no file citation.

Roberto confirmed on Dec 4 that the Volume appears under the Adora Agent's resources with status **Not synced**. The UI offers **Enable Content Search** and describes pre-indexing as optional. Azure Databricks release notes describe optional pre-indexing in August and automatic enablement for attached Volumes in October. The API attachment is visible in this workspace, and the index has yet to sync. [Azure Databricks release notes](https://learn.microsoft.com/en-us/azure/databricks/ai-bi/release-notes/2026)

**Workspace preview reported enabled.** On Dec 4, a colleague reported that a bug had hidden the preview. The next probe (`01f1f045b3041894a3a2a14b77b3ac22`) still returned no citation. After the admin reported that **Analyze Files in Volumes with Genie Agents** appeared to be on, the configuration API accepted reapplying the existing Agent configuration. The next probe (`01f1f0462106102b82a425fd4c75f660`) returned `SOURCE_UNAVAILABLE` from the content search tool.

**Plain-filename test.** On Dec 4, re-uploaded both originals as `Adora_to_Servco_KPI_Calculations.md` and `Adora_to_Servco_KPI_Calculations.pdf`. SHA-256 readback checks matched both originals. The first Agent-mode probe targeting the new names (`01f1f0477664164189a5a71c76d19af5`) returned `SOURCE_UNAVAILABLE` and no citation. With Roberto's approval, reverified the content hashes and removed the two originals. The managed Volume now contains only the two plain-named copies. The existing Agent attachment was preserved. An immediate retest (`01f1f047ccd214bc9071dadfc721b734`) returned `SOURCE_UNAVAILABLE` and no citation.

**Indexing delay or platform issue.** Genie Code reported detaching and reattaching the managed Volume on Dec 4 and restoring its source description. It suggested the previous search index may have remained in use after the filename changes. The state of that index and whether a new build started are unverified. Genie Code suggested retrying after indexing has had time to run and using 10–15 minutes after reattachment as a troubleshooting window. Record the elapsed time, conversation ID, and any file citation from a fresh Agent-mode probe. If retrieval still returns `SOURCE_UNAVAILABLE` after that window, capture it as a possible Databricks platform issue. The reattachment report and the suggested wait are troubleshooting evidence. A cited response is the completion check.

**ClickOps step retained for UI investigation.** On Dec 4, the Agent showed **Not synced** and displayed **Enable Content Search** guidance. Roberto found no actionable control in Agent resources or the Volume's **Details** tab. If the control becomes available, record where it appears and what it changes. The Dec 7 retrieval test closed the POC blocker. [Azure Databricks Volume indexing](https://learn.microsoft.com/en-us/azure/databricks/genie-agents/volumes#how-azure-databricks-prepares-your-files)

**Dec 7 retrieval passed.** In a fresh Agent-mode conversation (`01f1f275becf188a8799b483863214a6`), `content_search` retrieved and cited both files. Genie correctly described weighting watch time by plays and using the latest daily `video_play_curve` snapshot. The cause of the earlier unavailability and the exact time of recovery remain unverified. [Markdown citation](https://adb-4192082222593323.3.azuredatabricks.net/explore/data/volumes/hawaii_dev/context/managed__volume__context__marketing?o=4192082222593323&filePreviewPath=Adora_to_Servco_KPI_Calculations.md) · [PDF citation](https://adb-4192082222593323.3.azuredatabricks.net/explore/data/volumes/hawaii_dev/context/managed__volume__context__marketing?o=4192082222593323&filePreviewPath=Adora_to_Servco_KPI_Calculations.pdf)
