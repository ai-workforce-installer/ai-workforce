# AI Workforce for Claude

**You run the business. Your team handles the work.**

A ready-made AI team: a Chief of Staff and five team members (Operations, Marketing, Sales, Client Success, Finance). They learn your business, take work off your plate, and ask before anything leaves your hands. Everything they know lives in your own Notion.

**What you need**
- **Required:** a paid Claude plan that includes plugins and scheduled tasks, and a Notion account. Notion's free plan works: the team reads your workspace through saved views, which keep working when the free plan's query allowance runs out (existing workspaces: say "update my team workspace" once to add them).
- **Optional:** email, calendar and files (Gmail and Google, or Outlook and Microsoft 365). Without them the team works from what you paste in.
- **Usage:** how much of your Claude plan the team uses depends on how many recurring tasks you turn on. We haven't measured yet whether the Pro plan covers daily use, so start with one recurring task (the daily briefing, which also checks your inbox) and add more once you've seen the usage.

## Install

> **Don't use GitHub's green "Code" button or "Download ZIP".** That gives you a copy of the whole project (a file like `ai-workforce-main.zip`), and Claude rejects it with "Plugin failed validation". Use Option A or Option B below instead.

**Option A (recommended, updates itself):** no download needed.
1. Open the Claude desktop app and click **Customize** in the left sidebar. (In Cowork, open the Cowork tab first.)
2. Go to the **Plugins** tab.
3. Under **Personal plugins**, click **+**, then **Add marketplace**, then **Add from a repository**.
4. Paste `https://github.com/ai-workforce-installer/ai-workforce` and confirm.
5. Click **Browse plugins**, then **Install** next to **AI Workforce**.

To update later, return to **Customize → Plugins** and update AI Workforce. If no update shows, remove the AI Workforce marketplace and repeat steps 3 to 5; your Business Brain and recurring tasks are kept. (Claude's menus change from time to time; if yours look different, see Anthropic's guide, [Use plugins in Claude](https://support.claude.com/en/articles/13837440).)

**Option B (file):** use this only if Option A isn't available to you.
1. Download this exact file: [ai-workforce.plugin](https://github.com/ai-workforce-installer/ai-workforce/raw/main/download/ai-workforce.plugin). Its name ends in `.plugin`, not `.zip`.
2. In **Customize → Plugins**, choose the option to upload a plugin, select `ai-workforce.plugin` and click **Upload**.

A file install doesn't update itself: download and upload the new file for each release.

Claude Code: `/plugin install ai-workforce --marketplace ai-workforce-installer/ai-workforce`

## Check it worked

Start a **new** chat and ask: `Is my AI team installed?`

You get six short lines: the version you're on, how your team will run in that chat, which of your apps are connected, whether your workspace is set up, whether a newer version is out, and what to say next. Nothing is changed and nothing is sent.

## Then

1. Optional: connect Notion and your email and calendar apps now. If you skip this, setup asks what you use and walks you through connecting each one, waiting until it works. Only Notion is required.
2. Start a **new** chat and send: `Set up my AI team. My website is [your website].`

In one sitting, your Chief of Staff connects your apps, learns your business from your website, and has the team do its first real job with you. After that, just talk to your team: "Clear my desk" (everything waiting on you, one card at a time), "Have Marketing work on this", "What's my team been working on?", "Can someone handle this every Friday?", "Pause the team", "How's my pipeline?", "Set the weekly budget to 500". From your phone, without opening Claude: put the Gmail label **Team/To do** on an email, or forward it to yourself with a first line that starts "Team" and says what you want.

## Updating

1. **Installed from the repository (Option A):** in **Customize → Plugins**, update AI Workforce. If no update shows, remove the AI Workforce marketplace and add it again (Install, steps 3 to 5).
2. **Installed from a file (Option B):** download the new `ai-workforce.plugin` and upload it. A file never updates itself.
3. In a new chat, ask `Which version am I on?` It names the version and says whether your workspace has improvements waiting. If it does, say `Update my team workspace`: that only adds what's missing and never changes what you wrote.

Your recurring tasks need nothing: each follows the installed plugin on its next run. Your Business Brain is never touched by an update. Your team also tells you when a newer version is out, at the end of "What's my team been working on?".

## Good to know

AI Workforce is in beta. Your recurring tasks always follow the version of AI Workforce you have installed, so after you update the plugin they work the new way on their next run; the tasks themselves never change. When your team runs on its own, a built-in lock refuses the tools that send, delete, share or book (still being proven live in scheduled runs). A reply is sent for you only if you switch that on, and then only on your yes to that reply in a chat you are in. For what's enforced, what's been tested live and what hasn't yet, see [What you can rely on](plugins/ai-workforce/README.md#what-you-can-rely-on-and-how-we-know).

Full details: [plugins/ai-workforce/README.md](plugins/ai-workforce/README.md) · [Privacy](plugins/ai-workforce/PRIVACY.md)
