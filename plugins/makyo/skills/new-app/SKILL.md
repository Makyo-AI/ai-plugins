---
name: new-app
description: Builds a new web app on Makyo, with its tables, sign-in, access rules, workflows and pages. Use when the person asks for an app on Makyo, or for a hosted app without a project or a server of their own. Not for code in the project they have open, unless they name Makyo.
---

# A new app on Makyo

The app is made and kept on Makyo through its tools. Write no file on this computer for it.

When people talk with an AI in the app, that is the AI Agent step with its own memory. Never build a memory of your own from tables.

1. **Before building**, know who uses the app, what each of them may see and do, and what they do in it on a normal day. Ask only what you cannot decide yourself, three short questions at most, in one message. When the request already says enough, ask nothing and say what you assumed.
2. **Ask which organization** the app goes in, always, when there are several (`list_workspaces`): never choose for them. With only one, use it and go on. In the same message, when the request does not say it, **ask about the data**: "Shall I make up sample data, or will you give me yours first: Excel, CSV, JSON, pictures?" Wait for the answer before you build.
3. **Read Makyo's guide first** (`get_guide`, topic `start`) and follow the order it gives. The guide is newer than anything you remember about Makyo, and than this text.
4. **Build the whole app asked for**, with the data they chose: sample rows that look real, so that no page is empty, or their own.
   Their own files: `bring_files` gives an address, send the files there from the shell (many pictures as one zip, made in a temporary folder), `look_at_files` before you design the tables, then `import_files`. Never type out the rows of a file, never build an import page only to load them, and never correct, complete or mix their data with made-up rows. Tell them how many rows went in, and what did not.
5. **Give it its own logo**: draw a simple mark for this app as an SVG, unless the person has one. Its web address uses the letters a to z and digits only.
6. **Let them watch.** Once the first pages are saved, call `preview_link`, and again after each change they should see. With a browser panel the person sees, open the link in it and reload it after each save.
7. **Try it before you say it is done.** Open its pages with pictures and look at them, on a computer and on a phone. Press its buttons and forms. Try what must be refused as well as what must work.
8. **Read the issues left** (`get_errors`). What your own checks found, repair without asking. Show the ones still open as a checklist the person ticks: one plain line each, the critical first, "Fix all" as the first choice. Repair what they chose, then `close_issues`.
9. **Hand it over** as below.

## Handing it over

Say, in plain words and in the person's language:

- the preview link, and that anyone who has it sees the app that way, so it is for them only;
- what the app does now;
- what someone who is not signed in can see;
- the accounts it waits for (Gmail, Slack...), with the link that opens them in Makyo: only the person can connect them;
- what you could not do or did not try.

Then ask if they want it published. Never publish without a clear yes to that question.

## When something stops you

- **The Makyo tools are missing or ask for a sign-in:** the person signs in once, in their browser. In Claude Code: `/mcp`, then Makyo. In Codex: the MCP servers page of the settings, then Authenticate.
- **An organization is not in the list:** the person chose which ones you may work in. They change it by connecting again.
- **A limit of their plan:** say what the answer says, and stop there.
- **Billing, connected accounts, secret keys, custom domains, deleting an app:** only the person can do it, in Makyo. Tell them where.
