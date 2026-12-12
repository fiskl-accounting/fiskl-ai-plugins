# Public-directory submission

Prepared package: `plugins/fiskl`, version 0.3.1.

## Prepared locally

- Production MCP URL and OAuth endpoints, including Dynamic Client Registration.
- Listing metadata and accessible website, support, privacy and terms URLs.
- Existing Fiskl icon, three skills and MCP dependency declarations.
- Five positive and three negative review cases in the plugin manifest.
- License covering Claude, ChatGPT and Codex, retaining Fiskl's proprietary terms.
- Build script producing a plugin-root ZIP without repository or personal files.

## Complete before public submission

1. The public repository is `fiskl-accounting/fiskl-ai-plugins`; its URL is already
   in `plugins/fiskl/.codex-plugin/plugin.json`. Commit and push the final reviewed
   source changes after the run is complete, then rebuild the submission ZIP.
2. Review the publisher identity, license, branding, listing text and intended
   country availability. No country list has been invented in this draft.
3. Set up a dedicated reviewer account with sample data and the necessary plan
   and permissions. Enter credentials privately in the dashboard, never in Git.
   It must not require interactive MFA or approval from a real customer.
4. Follow [the fixture and test runbook](REVIEW-RUNBOOK.md). Select an unambiguous
   USD test money account and update its name in the sale prompt if necessary.
   Ensure the explicit test date is open. Use disposable sample records.
5. Install this package in a clean test connection. Run all five positive and
   three negative cases against the reviewer account. The fifth positive case
   creates one taxable sale after approval; use only the review account. Record actual
   outcomes and correct any failing instructions or server behavior. These cases
   are not all complete until the local execution evidence records all eight passes.
   Current private evidence is saved under ignored `.local-review/` and must not
   be copied into the public repository or plugin ZIP.
6. Use [the recording script](RECORDING-SCRIPT.md) to capture the walkthrough.
   Add its accessible URL as
   `extensions.com.openai.review.demo_recording_url` in the manifest. Rebuild.
7. Upload the ZIP at <https://platform.openai.com/plugins> using the verified Fiskl
   publishing identity. Complete automated metadata, skills and tool scans.
8. Complete the portal's domain challenge on the MCP hostname or an eligible
   parent domain at the exact URL it provides. Do not overwrite another plugin's
   challenge token. Connect OAuth and inspect discovered tools in the portal.
9. Enter private reviewer credentials, resolve required findings, submit for
   review, and publish the approved version when ready.

The public GitHub marketplace installation has been verified. The installed
plugin connection has been verified, and the user has identified its company as
a production-hosted test environment suitable for review. All eight reviewer cases were exercised successfully in this chat, including
one explicitly approved sale and handling of its untrusted note. Evidence is
local and ignored by Git. The installed runtime was 0.3.0; candidate 0.3.1 only
updates submission metadata and keeps those runtime skills and MCP settings
unchanged. A recorded walkthrough and reviewer sign-in accessibility still
need completing. No directory
submission has been made by preparing this folder.

## Checks and limits

Run `python3 scripts/build.py --check-remote`. It validates package references,
marketplace resolution, review-case counts, OAuth discovery consistency, listing
URL availability, and ZIP layout. It also rejects common credential patterns and
unexpected package file types. That scan is not proof that every possible secret
has been detected; include only reviewed source files.

GitHub marketplace installation was verified in an isolated configuration.
The reviewer scenarios were exercised through the installed plugin in this chat.
Local structural validation and these results do not replace OpenAI portal scans
or guarantee acceptance. Keep the test fixture available for reviewers.

Changes to skills or metadata require a new package ZIP. Hosted MCP changes are
handled by the directory's tool scanning process. Recheck current requirements:

- <https://developers.openai.com/plugins/deploy/submission>
- <https://developers.openai.com/plugins/build/plugins>
