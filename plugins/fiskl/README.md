# Fiskl for ChatGPT and Codex

Connect your Fiskl account and use its hosted accounting tools with three bundled
workflows: verify your connection, diagnose the books, and record transactions.
An active Fiskl account and the relevant subscription features are required.

Sign in through Fiskl's OAuth consent screen during connection setup. The MCP
endpoint is `https://my.fiskl.com/mcp`. Each user authorizes their own company;
this package contains no account credentials or company records. Access is
limited by the user's permissions, consent and subscription.

## Connect and verify

1. Install Fiskl and start a new conversation with the plugin enabled.
2. Select Connect or Sign in when prompted. Sign in on Fiskl's OAuth page with
   the account you intend to connect. For public-directory review, use the demo
   login supplied privately in the submission portal's Review details.
3. If company selection is shown, select the intended company. Reviewers should
   select the demo company named in those private instructions.
4. Review and approve the requested Fiskl permissions, then return to ChatGPT or
   Codex to finish the connection.
5. Ask: “Call me_permissions first, then company_info, and tell me the connected
   company, base currency, accounting basis and fiscal year end.” Confirm the
   returned company before continuing. This verification makes no accounting
   changes and sends no emails.

For a direct MCP test in ChatGPT on the web, use Add custom MCP server, enter
`https://my.fiskl.com/mcp`, and select OAuth with Dynamic Client Registration
(DCR) to match this package. This tests the hosted connection; install the
complete package to test its bundled skills as well.

If connection fails, note whether it happens before sign-in, during sign-in, or
on return from consent. Record the error and time with time zone for support.
Keep passwords, tokens and authorization codes out of screenshots and reports.

Try:

- “Check my Fiskl connection and tell me which company it accesses.”
- “Check my books for possible mistakes this quarter.”
- “Explain why this report figure looks wrong.”
- “Preview this expense before recording it.”

Manual transaction creation and fixed-asset registration use a preview and
approval before posting. Receipt scanning follows company settings and may create
a review draft or post to Accounts Payable directly; the scanning workflow explains
this before upload. Invoice emails require explicit authorization. Manual journals,
deletion and tax-return submission are not exposed by this package's workflows.

Financial and tax treatment must follow the user's or their accountant's
instructions. Possible anomalies are not automatically confirmed errors.

[Connection help](https://help.fiskl.com/integrations/public-api/connect-ai-assistant)
· [Support](https://help.fiskl.com/)
· [Privacy](https://fiskl.com/legal/privacy-policy/)
· [Terms](https://fiskl.com/legal/customer-terms-of-service/)

See LICENSE.txt for usage and redistribution terms.
