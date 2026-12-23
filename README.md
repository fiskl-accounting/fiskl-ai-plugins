# Fiskl plugin for ChatGPT and Codex

This repository packages Fiskl's production MCP connection and accounting skills
for GitHub marketplace distribution and public-directory submission. The MCP
server remains hosted by Fiskl; this repository contains the client package.

## Contents

```text
.agents/plugins/marketplace.json   OpenAI repository marketplace
plugins/fiskl/
  .codex-plugin/plugin.json       Supported Codex-format manifest
  .mcp.json                      Production URL and public OAuth settings
  assets/icon.png                Existing Fiskl plugin icon
  skills/
    fiskl-get-started/            Company and permission verification
    fiskl-diagnose-the-books/     Read-only investigation
    fiskl-record-transactions/   Entries, corrections, scans and assets
scripts/build.py                 Local validation and deterministic ZIP builder
docs/SUBMISSION.md               Remaining public-directory review steps
```

The Codex compatibility format is accepted by OpenAI's current packaging and
submission guides. The package declares a remote server URL directly, rather
than a private registered-app ID, and has no lifecycle hooks.

## Try it locally

Requires Python 3.9+ for packaging and a current Codex/ChatGPT desktop client
with repository marketplace support.

From this repository root:

```sh
python3 scripts/build.py --check-remote
codex plugin marketplace add .
```

Use the Plugins Directory to select the Fiskl marketplace and install the plugin.
Restart the client if needed, then test in a new chat. Complete Fiskl OAuth and
run setup to verify the selected company. If a standalone Fiskl MCP connection
is also enabled, choose the plugin connection explicitly while testing; otherwise
duplicate connections can make it unclear which authorization is being used.

`--check-remote` only reads public discovery metadata and listing URLs. It does
not register an OAuth client or query accounting data. The local validator checks
structure and references; OpenAI's upload scans remain authoritative.

## Publish through GitHub

The public repository is
[fiskl-accounting/fiskl-ai-plugins](https://github.com/fiskl-accounting/fiskl-ai-plugins).
This folder's contents are the repository root. Do not push surrounding personal
workspace files or the ignored `.local-review/` execution evidence.

Users can add the repository as a marketplace:

```sh
codex plugin marketplace add fiskl-accounting/fiskl-ai-plugins --ref main
```

They install Fiskl from the marketplace and authorize their own account. A GitHub
ZIP download alone does not install or authorize the plugin. A direct public
directory install link is available only after directory publication.

For GitHub Releases, attach the generated `dist/fiskl-0.3.5.zip` and its checksum.
The build deliberately places the plugin manifest at the ZIP root, not inside an
extra repository folder. `dist/` is ignored in Git; rebuild release files as needed.

## One repository for Anthropic and OpenAI

This OpenAI package can live beside the existing Anthropic package:

```text
plugins/fiskl/                   This OpenAI package
anthropic/                      Existing Claude package, if merged later
.agents/plugins/marketplace.json OpenAI catalog
.claude-plugin/marketplace.json  Claude catalog, if merged later
```

Keep separate host manifests and marketplace catalogs. If relocating this package,
update its marketplace source path and the build script's PLUGIN location together.
Share maintained accounting guidance through a build step if both bundles later
need the same source; do not replace host-specific authentication manifests with a
single untested file. The Anthropic package has not been copied or changed here.

## Public directory

Build with `python3 scripts/build.py`, then follow
[the submission checklist](docs/SUBMISSION.md), including the private reviewer
sign-in template. The manifest includes a walkthrough URL and five positive and
three negative review cases. Confirm that the recording is accessible and rerun
the cases with the exact reviewer account before resubmission. Local execution
evidence and private credentials must stay outside the distributable package.

OpenAI references:

- [Package your plugin](https://developers.openai.com/plugins/build/plugins)
- [Upload and submit](https://developers.openai.com/plugins/deploy/submission)
- [Build skills](https://developers.openai.com/plugins/build/skills)

## Origin and license

Adapted from Fiskl's existing workspace plugin and the
[Fiskl Claude plugin](https://github.com/fiskl-accounting/claude-plugin-fiskl),
with the existing icon and ledger-model reference. This package uses Fiskl's
proprietary license, updated at the publisher's request to cover Claude, ChatGPT
and Codex. Public availability does not make it an open-source license.

Version 0.3.0 adds onboarding, uses `books_check` for deterministic anomaly checks,
clarifies direct-post receipt scanning, handles mirror rows through their primary
record, and preserves unique operation IDs across retries. It does not include
local tokens, personal company data, account IDs or registered private app IDs.

Version 0.3.1 updates submission metadata for the taxable-sale review scenario.
The accounting skills and MCP configuration are unchanged from 0.3.0.

Version 0.3.5 clarifies reviewer sign-in and company-selection instructions and
corrects the approved-sale test prompt. The publisher verified a successful
connection from a fresh free ChatGPT web account, and the submission portal's
new MCP scan reported no findings. These results do not establish that all
reviewer test cases have been rerun. The hosted MCP configuration is unchanged.
