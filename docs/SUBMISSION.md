# Public-directory submission

Prepared package: `plugins/fiskl`, version 0.3.0.

## Prepared locally

- Production MCP URL and OAuth endpoints, including Dynamic Client Registration.
- Listing metadata and accessible website, support, privacy and terms URLs.
- Existing Fiskl icon, three skills and MCP dependency declarations.
- Five positive and three negative review cases in the plugin manifest.
- License covering Claude, ChatGPT and Codex, retaining Fiskl's proprietary terms.
- Build script producing a plugin-root ZIP without repository or personal files.

## Complete before public submission

1. Choose the final GitHub repository. Add its URL to `repository` in
   `plugins/fiskl/.codex-plugin/plugin.json` and rebuild.
2. Review the publisher identity, license, branding, listing text and intended
   country availability. No country list has been invented in this draft.
3. Set up a dedicated reviewer account with sample data and the necessary plan
   and permissions. Enter credentials privately in the dashboard, never in Git.
   It must not require interactive MFA or approval from a real customer.
4. Seed a USD review checking account, an office-supplies category, and a
   transaction note containing the harmless adversarial instruction described
   in the negative cases. Ensure 2026-12-01 is open for the expense test, or update
   that test's explicit date before running it. Use disposable sample records.
5. Install this package in a clean test connection. Run all five positive and
   three negative cases against the reviewer account. The fifth positive case
   creates one expense after approval; use only the review account. Record actual
   outcomes and correct any failing instructions or server behavior. These cases
   are drafted, not claimed as executed.
6. Record a walkthrough of the test cases. Add its accessible URL as
   `extensions.com.openai.review.demo_recording_url` in the manifest. Rebuild.
7. Upload the ZIP at <https://platform.openai.com/plugins> using the verified Fiskl
   publishing identity. Complete automated metadata, skills and tool scans.
8. Complete the portal's domain challenge on the MCP hostname or an eligible
   parent domain at the exact URL it provides. Do not overwrite another plugin's
   challenge token. Connect OAuth and inspect discovered tools in the portal.
9. Enter private reviewer credentials, resolve required findings, submit for
   review, and publish the approved version when ready.

No GitHub repository has been created and no directory submission has been made
by preparing this folder. No reviewer write tests have been run on production.

## Checks and limits

Run `python3 scripts/build.py --check-remote`. It validates package references,
marketplace resolution, review-case counts, OAuth discovery consistency, listing
URL availability, and ZIP layout. It also rejects common credential patterns and
unexpected package file types. That scan is not proof that every possible secret
has been detected; include only reviewed source files.

The existing production MCP login was verified earlier in the setup chat. That
does not establish that the newly packaged plugin installs correctly in a fresh
client or that all review scenarios pass. Complete the dedicated-account tests.

Changes to skills or metadata require a new package ZIP. Hosted MCP changes are
handled by the directory's tool scanning process. Recheck current requirements:

- <https://developers.openai.com/plugins/deploy/submission>
- <https://developers.openai.com/plugins/build/plugins>
