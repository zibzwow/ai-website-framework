# AWDF knowledge library

The shared catalog lets an authorized agent find reusable knowledge by brand and GEO. It does not grant access to external files and is not itself a source of facts.

## Navigation

Start at [CATALOG.md](CATALOG.md). Follow [knowledge standard](../standards/knowledge.md). Match exact identity and target market; inspect the actual selected snapshot. For a registered snapshot use its immutable revision/reference, never a mutable URL alone.

## Storage model

Use simple Markdown or accessible versioned source documents. Suggested paths for reusable material cleared for this repository's audience:
- knowledge/brands/<brand-id>/global/
- knowledge/brands/<brand-id>/geo/<geo>/
- knowledge/geo/<geo>/

Use stable lowercase brand identifiers and explicit country codes (ISO alpha-2 when a country is intended); WW belongs to global scope, not a GEO-specific folder. Paths are conventions, not a mandate to create empty folders. Actual snapshots may instead live in another authorized private repository or approved storage; the catalog records their stable locators and exact revisions. Do not add a locator if its disclosure itself is restricted. Maintain restricted pointers in the appropriate access-controlled workspace, not in this shared repository.

Only source material explicitly cleared for the repository's authorized audience may be stored here. Private account observations, credentials, personal data, client-sensitive files and licensed content without redistribution rights must not be copied here. Reference permitted source IDs/locations and access limitations; keep private originals outside public website output. Do not assume a private GitHub repository is equivalent to permission to share all documents.

## Adding or refreshing a KB

An authorized maintainer prepares a [snapshot](../templates/KNOWLEDGE.md), checks actual source scope and freshness, registers the immutable reference in the catalog and records supersession if needed. Review public-use constraints separately from internal access. New snapshots do not automatically change old projects. Use a normal branch and PR workflow for changes to this repository; no application, API or database is required.

The initial catalog contains no registered factual KBs. No real brand records, private screenshots or previous project source files have been migrated in AWDF-005.2. A fictional example is provided outside the live catalog in [examples/knowledge-example.md](../examples/knowledge-example.md).
