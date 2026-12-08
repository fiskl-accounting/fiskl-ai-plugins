# Fiskl for ChatGPT and Codex

Connect your Fiskl account and use its hosted accounting tools with three bundled
workflows: verify your connection, diagnose the books, and record transactions.
An active Fiskl account and the relevant subscription features are required.

Sign in through Fiskl's OAuth consent screen during connection setup. The MCP
endpoint is `https://my.fiskl.com/mcp`. Each user authorizes their own company;
this package contains no account credentials or company records. Access is
limited by the user's permissions, consent and subscription.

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
