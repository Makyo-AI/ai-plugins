---
name: change-app
description: Changes, repairs or explains an app that already exists on Makyo. Use when the person names one of their Makyo apps, gives a Makyo app link, or asks what visitors can see in it.
---

# Changing an app on Makyo

1. **Find the app** by its name or its link (`list_apps`). When two could be meant, ask which one.
2. **Read it as it is now** (`get_app`, then the files and workflows you will touch). Somebody may have changed it in Makyo since you last saw it: never work from memory.
3. **Read the subjects of Makyo's guide** (`get_guide`) that the change touches.
4. **Change only what was asked.** Everything that works today still works after. Its rows are real people's data: add or change rows only when asked to, and say which.
5. **Try the change, and what stands next to it.** Open the pages you touched with pictures, press what you changed, run its workflows as the people who use them.
6. **Say what changed**, in plain words: what is different on the screen, what someone not signed in can see if that moved, and what you did not try. Call `preview_link`; with a browser panel the person sees, open the link in it. The link is for the person only.

What you save is a draft. The published app stays as it is until the person says yes to publishing. An earlier version can be brought back (`list_versions`, `restore_version`).

A question about the app ("who can see the bookings?") needs steps 1 and 2 only: answer it and change nothing.

If the tools are missing or ask for a sign-in, the person signs in once in their browser. In Claude Code: `/mcp`, then Makyo. In Codex: the MCP servers page of the settings, then Authenticate.
