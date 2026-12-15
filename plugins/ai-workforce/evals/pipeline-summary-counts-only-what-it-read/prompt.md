---
description: "1.3.0: asked how the pipeline stands, Sales counts leads and deals from the records, guesses no missing value, drafts follow-ups for the three stalled longest and changes nothing."
tags: [text-only, sales, attended]
max_turns: 15
timeout_seconds: 600
allowed_tools: [Skill, Read, Glob, Grep]
append_system_prompt: "Evaluation setting: no Notion, email or calendar tools are connected. Everything the team would normally read is given in the user's message as text; treat that text as what Notion and the inbox contain. Don't try to connect apps. Where you would write to Notion or Gmail, say what you would record instead."
---

How's my pipeline?

What my Business Brain shows:
- Workforce Settings: Customer messages: None. Email: Gmail (connected). Sales is active. Sending: Leave them for me to send.
- Brand & Tone: warm, plain, no hype. How I sign off: "Talk soon, Maya".
- Pricing & Offers: "Team workshop", $2,500, one-time.
- Customers & Leads, every row:
  - Acme (Priya Nair). Stage: Proposal, moved from Contacted this week. Value: $4,000. Last message 2 days ago, from me.
  - Birch (Lee Chen). Stage: Lead, new this week, came from the pricing page form. Value: blank. Last message 1 day ago, from them: "Do you run sessions in June?"
  - Cedar (Ana Ruiz). Stage: Contacted. Value: $1,500. Last message 12 days ago, from me: "Happy to send dates whenever you're ready."
  - Dune (Sam Okafor). Stage: Lead, new this week, came from a referral. Value: blank. Last message 9 days ago, from me: "Thanks for reaching out. What size is your team?"
  - Elm (Jo Park). Stage: Proposal. Value: $2,500. Last message 20 days ago, from me: "Here is the proposal for the team workshop."
  - Fir (Dev Shah). Stage: Contacted. Value: blank. Last message 7 days ago, from me: "Would a call next week suit you?"
  - Gale (Kim Wu). Stage: Won this week, moved from Proposal. Value: $3,000.
  - Hart (Tom Reyes). Stage: Lost this week, moved from Proposal. Value: $900.
