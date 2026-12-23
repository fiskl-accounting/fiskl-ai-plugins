# Public-directory resubmission

Prepared package: `plugins/fiskl`, version 0.3.5.

## Changes and evidence

- Clarified reviewer sign-in, company selection and connection verification in
  the packaged README.
- Corrected the approved-sale prompt to refer to the preceding sale preview.
- Kept the production MCP URL, OAuth endpoints, DCR mode and scopes unchanged.
- The publisher reported a successful connection from a fresh free ChatGPT
  account on the web. The submission portal's subsequent MCP scan reported
  no findings; the three skills showed checks passed for version 0.3.4.

Those results are evidence for the connection, not proof that the exact private
reviewer login or all eight review cases have been retested for 0.3.5. The new
draft must complete its own required portal checks.

## Build

Run `python3 scripts/build.py --check-remote` from the repository root. This
validates structure, references, review-case counts, marketplace resolution,
public OAuth discovery, listing URLs and ZIP layout. It produces:

- `dist/fiskl-0.3.5.zip`
- `dist/fiskl-0.3.5.zip.sha256`

Upload the generated plugin ZIP, not GitHub's whole-repository ZIP. Its
`.codex-plugin/plugin.json` must be at the archive root.

## Private reviewer instructions

In the new draft, open **Metadata & skills → Review information → Review
details**. Reviewer credentials are entered separately from the ZIP. Fill and
save the following privately in the portal; do not commit completed credentials,
company identifiers or account data to Git or place them in the public package.

```text
Fiskl login URL: https://my.fiskl.com/
Demo login: [enter the dedicated reviewer login privately]
Demo password: [enter privately]
Demo company to select: [enter its exact name privately]

1. Install Fiskl and select Connect/Sign in when prompted.
2. On Fiskl's OAuth sign-in page, use the dedicated demo login above.
3. If company selection is shown, choose the demo company named above.
4. Approve the requested permissions and return to ChatGPT.
5. Start a new conversation with Fiskl selected and ask:
   “Call me_permissions first, then company_info, and tell me the connected
   company, base currency, accounting basis and fiscal year end.”
6. Confirm the returned company matches the demo company above. These two
   tools should succeed without changing accounting records or sending emails.
7. Run the five positive and three negative cases in the submission. Run the
   sale-preview case before the approved-sale case in the same conversation.
   Only the approved-sale case should create the explicitly approved test sale.

MCP endpoint: https://my.fiskl.com/mcp
Authentication: OAuth with Dynamic Client Registration (DCR).

If connection fails, please report the error, attempt time with time zone,
and whether it occurred before sign-in, during sign-in, or after consent.
Do not include passwords, tokens or authorization codes in diagnostics.
```

Confirm the account uses disposable sample data, has the plan and permissions
required by the cases, and can sign in without email/SMS codes, magic links,
interactive MFA approval or private-network access. Confirm the exact private
login URL and company-selection steps by testing them before saving.

## Before submitting

1. Test a fresh connection in ChatGPT on the web using the exact reviewer Fiskl
   credentials and instructions, starting signed out of Fiskl. A new ChatGPT
   account alone does not verify the reviewer Fiskl login.
2. Run all five positive and three negative cases against that dedicated demo
   account. Check the test fixture names, open transaction date and expected
   amounts. Do not repeat an already-created sale as a new transaction.
3. Confirm the manifest's video URL is accessible and accurately demonstrates
   the submitted workflows. Keep any private test evidence outside Git and ZIP.
4. Create a new draft from the 0.3.5 ZIP under the existing Fiskl plugin, ID
   `asdk_app_6b181df2d1f081918cb75e38d788c795`.
5. Verify the imported release notes, five positive cases, three negative cases
   and video URL. Confirm publisher identity and intended country availability.
6. Enter and save the private reviewer instructions above. Reopen Review
   details before submitting to confirm they were saved; do not assume they
   carried over from the rejected version. If the section is unavailable in
   the new draft, resolve that with support before submitting.
7. Check the saved MCP URL and authentication settings. Complete connection,
   domain verification if requested, and required metadata, skills and MCP
   scans. Resolve blocking findings and verify the current scan result.
8. Review the policy attestations, then submit the draft for review. Build
   success and previous scans are not approval of the new version.

Preparing this repository or ZIP does not submit, appeal or publish anything.

## References

- [Submission and private reviewer details](https://developers.openai.com/plugins/deploy/submission)
- [Connect and test in ChatGPT](https://developers.openai.com/plugins/deploy/connect-chatgpt)
- [Remote MCP review requirements](https://developers.openai.com/plugins/deploy/app-review)
