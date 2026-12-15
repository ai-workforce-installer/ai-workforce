# Privacy

AI Workforce is a plugin for Claude: written instructions for a team of assistants, six team-member briefs, and one small safety check. It runs inside your own Claude account and works with apps you connect yourself.

## What the plugin collects
Nothing. There is no AI Workforce server, account, analytics or tracking. Nothing you write, and nothing your team reads or prepares, is sent to the people who make this plugin.

## Where your information lives
- **Your Claude account.** Your conversations and scheduled tasks are handled by Anthropic under your Claude plan's terms and Anthropic's privacy policy.
- **Your Notion workspace.** Everything your team knows and records (your Business Brain: settings, priorities, briefings, open work, approvals) is kept in pages you own.
- **Your email, calendar and file apps,** if you connect them. Your team reads them and saves reply drafts there. Nothing is sent, deleted, shared or booked without your yes.
- **HighLevel,** only if you connect it. Your team reads conversations there and writes replies for you to copy.

Each of those services handles your information under its own terms. You choose which to connect, and you can disconnect any of them in Claude at any time.

## Connections that come with the plugin
The plugin lists two connectors so Claude can offer them: Notion's (`mcp.notion.com`) and HighLevel's (`services.leadconnectorhq.com`). Neither can see anything until you sign in to it and allow access.

## The one request the plugin makes outside your apps
When you ask what your team has been working on, or check your install, it may read one small public text file in this plugin's GitHub repository to see whether a newer version exists. That request carries nothing about you or your business.

## The safety check
When your team runs on its own, a check decides whether a tool may be used and refuses the ones that send, delete, share or book. It runs where Claude runs your session. It looks at the tool call in front of it and at that session's own record (to tell whether a recurring task started the run), keeps a small note in a temporary folder, and sends nothing anywhere.

## Removing everything
Uninstall the plugin in Claude, delete its scheduled tasks, and delete the Business Brain page in Notion. Nothing is left anywhere else, because nothing was ever sent anywhere else.

## Questions
Open an issue in this plugin's repository, or write to the address on your purchase receipt.
