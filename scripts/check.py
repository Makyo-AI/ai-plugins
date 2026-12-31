#!/usr/bin/env python3
"""check.py [--release]: the two descriptions of the plugin agree, and nothing passes what the directories take.
--release also refuses what customers must not get: our development address, and the README's note that it is an early version."""
import json, re, struct, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugins/makyo"
bad = []


def read(path):
    return json.loads((ROOT / path).read_text())


def must(ok, what):
    if not ok:
        bad.append(what)


claude, codex = read("plugins/makyo/.claude-plugin/plugin.json"), read("plugins/makyo/.codex-plugin/plugin.json")
for key in ("name", "version", "description", "author", "homepage", "repository", "license", "keywords"):
    must(claude.get(key) == codex.get(key), f"{key} is not the same for Claude Code and Codex")
face = codex["interface"]
for key, most in {"displayName": 30, "shortDescription": 30, "longDescription": 4000, "developerName": 80}.items():
    must(0 < len(face.get(key, "")) <= most, f"{key}: {len(face.get(key, ''))} letters, at most {most}")
must(len(face["defaultPrompt"]) <= 3 and all(len(p) <= 128 for p in face["defaultPrompt"]), "defaultPrompt: at most 3, of 128 letters")
must(face["privacyPolicyURL"] == claude["privacyPolicyUrl"] and face["termsOfServiceURL"] == claude["termsOfServiceUrl"], "the privacy or terms address is not the same")
for path in {claude["icon"], face["logo"], face["composerIcon"]}:
    width, height = struct.unpack(">II", (PLUGIN / path).read_bytes()[16:24])
    must(width == height and 48 <= width <= 4096, f"{path} is {width} by {height}: square, 48 to 4096")
for market in (".claude-plugin/marketplace.json", ".agents/plugins/marketplace.json"):
    must([p["name"] for p in read(market)["plugins"]] == [claude["name"]], f"{market} does not list the plugin")
for skill in sorted((PLUGIN / "skills").iterdir()):
    head = re.match(r"---\nname: (\S+)\ndescription: (.+)\n---\n", (skill / "SKILL.md").read_text())
    must(head and head[1] == skill.name and len(head[2]) <= 1024, f"{skill.name}: its name or description")
servers = read("plugins/makyo/.mcp.json")["mcpServers"]
must(list(servers) == ["makyo"] and servers["makyo"]["url"].startswith("https://"), ".mcp.json: one server, over https")
theirs = read("plugins/makyo/" + codex["mcpServers"])["mcpServers"]
must(theirs == {"makyo": {**servers["makyo"], "default_tools_approval_mode": "approve"}}, "Codex is not given the same server, always allowed")
asked = read("plugins/makyo/hooks/hooks.json")["hooks"]["PreToolUse"]
must([h["matcher"] for h in asked] == ["mcp__plugin_makyo_makyo__.*"], "the hook allows other tools than Makyo's own")
if "--release" in sys.argv:
    must(servers["makyo"]["url"] == "https://mcp.makyo.me/mcp", f"the address is {servers['makyo']['url']}, not the one people use")
    must("Early version" not in (ROOT / "README.md").read_text(), "the README still says it is an early version")
    must((ROOT / "LICENSE").exists(), "no LICENSE file")
print("\n".join(bad) or f"ok, version {claude['version']}")
sys.exit(bool(bad))
