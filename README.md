# Makyo for Claude Code and Codex

Describe an app in your chat, and your AI builds it on [Makyo](https://makyo.ai): real tables, sign-in, rules for who sees which data, workflows that run on the server, and hosting. You look at a private preview first. Nothing is published until you say yes.

> **Early version.** It works with Makyo's test server for now: good for trying, not yet for an app your business depends on.

You need a Makyo account. Your AI does the work on your own Claude or ChatGPT plan.

## Claude Code

```
claude plugin marketplace add Makyo-AI/ai-plugins
claude plugin install makyo@makyo
```

Start Claude Code, type `/mcp`, choose Makyo and sign in. In the VS Code extension, type `/plugins` and add `Makyo-AI/ai-plugins` on the Marketplaces tab.

## Codex

```
codex plugin marketplace add Makyo-AI/ai-plugins
codex plugin add makyo@makyo
codex mcp login makyo
```

In the ChatGPT desktop app, restart after the first line, then install Makyo from the plugins.

## Signing in

Your browser opens a Makyo page. Tick the organizations your AI may work in, and press Allow. It can do there what you can do yourself, never more, and it can never pay, read your secret keys or delete an organization. Disconnect it at any time in your account settings, under API keys.

## Then just ask

- Build a booking app for a pottery studio on Makyo
- Build a sales CRM on Makyo where each rep only sees their own deals
- In my Makyo app Pottery, who can see the names and emails of the people who signed up?

## What is in it

- the address of Makyo's tools (MCP), which your AI signs in to;
- two short guides for your AI: `new-app` and `change-app`.

It runs no program on your computer and reads none of your files.

[Privacy](https://makyo.ai/privacy) · [Terms](https://makyo.ai/terms) · MIT licence
