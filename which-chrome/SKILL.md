---
name: which-chrome
description: Identifies each Chrome browser connected to Claude by its Google account (profile name + email) instead of "Browser 1 / Browser 2". Use it BEFORE any work in Claude in Chrome whenever several browsers are connected, whenever a browser has to be chosen or changed, or when the user says, in any language, "which Chrome", "which account", "use the <profile name> Chrome", "switch browser", /which-chrome.
---

# which-chrome

The user has several Chrome profiles, one per Google account. The names "Browser 1, Browser 2" mean nothing to them. Never show those names or a deviceId: always show the profile name and the email. Answer in the user's language.

## Steps

1. Call `mcp__claude-in-chrome__list_connected_browsers` (load it with ToolSearch if it is deferred).
2. Get the deviceId → account table:
   - If a shell on the user's computer is available: run `python which_chrome.py --json` (the file is in this skill's folder; read-only, always current).
   - Otherwise (sandbox with no access to the disk): use the fallback table below. A deviceId is stable for a given profile.
3. Match on `deviceId`. A connected browser that is not in the table is shown as "Unknown Chrome (another device?)".
4. Decide:
   - The user named an account or a profile → `select_browser` with the matching deviceId, without asking, then confirm in one line: "Working in the <profile> Chrome (<email>)."
   - The wanted account is not connected → say so: "The <profile> Chrome is not open, or the extension is not connected in it. Open it, then tell me."
   - Nothing specified and several browsers connected → ask ONE question (AskUserQuestion if available) whose choices read "<Profile> — <email>", marking the one currently in use (`inUse`). Then `select_browser`.
   - Only one browser connected → use it and state the account in one line.
5. If the target site clearly belongs to one account, offer that account as the first choice.

## Fallback table

To be filled in by the user with the output of `python which_chrome.py` (only needed where the script cannot run).

| deviceId | Profile | Account |
|---|---|---|
| 00000000-0000-0000-0000-000000000000 | Example | example@example.com |

If a connected deviceId is not in the table and a shell is available, run the script again and update this table.
