<div align="center">

# which-chrome

**Claude asks "Browser 1 or Browser 2?"<br>You answer "the one with my work email." Now it understands.**

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
![Python 3](https://img.shields.io/badge/python-3.8+-3776AB.svg)
[![Claude](https://img.shields.io/badge/built%20for-Claude-d97757.svg)](https://claude.ai)
![Platform: Windows](https://img.shields.io/badge/tested%20on-Windows-0078D4.svg)
![Status: alpha](https://img.shields.io/badge/status-alpha-orange.svg)

[The problem](#the-problem) ·
[What you get](#what-you-get) ·
[Quick start](#quick-start) ·
[How it works](#how-it-works) ·
[Privacy](#privacy) ·
[Limits](#limits)

</div>

---

## The problem

You run several Chrome profiles: one for work, one for the side business, one for personal mail.
Each has the Claude in Chrome extension. You ask Claude to open your inbox, and it replies:

> 3 browsers are connected: **Browser 1**, **Browser 2**, **Browser 3**. Which one?

You have no idea. Neither does Claude. So you guess, it opens the wrong mailbox, and you start over.

**which-chrome** is a small Claude skill that replaces those numbers with what you actually know:
the profile name and the Google account signed in to it.

## What you get

| Before | After |
|---|---|
| Browser 1 | **Personal** · jane@example.com |
| Browser 2 | **Work** · jane@acme.example |
| Browser 3 | **Side project** · hello@sideproject.example |

- 🪪 **Accounts, not numbers.** Every browser choice is shown as `Profile · email`.
- 🗣️ **Just say the name.** "Use the Work Chrome" selects the right browser with no question asked.
- 🚦 **Honest when it can't.** If the profile you want is closed or not connected, Claude says so
  instead of quietly using another one.
- 🔒 **Read-only and offline.** One Python file, standard library only, no network calls.

## Quick start

**Claude Code**

1. Copy the `which-chrome` folder into `~/.claude/skills/`.
2. Start a new session and type `/which-chrome`.

To make it the default in every session, add this line to `~/.claude/CLAUDE.md`:

```
Before any action in Claude in Chrome, apply the which-chrome skill: show browsers by profile name and Google email, never as "Browser 1 / Browser 2".
```

**Cowork and the Claude app**

1. Run the script once and paste its output into the fallback table in `SKILL.md`
   (a sandbox usually cannot read your Chrome folder, so the table stands in for the script).
2. Zip the `which-chrome` folder and import it in the skills settings.

**Try the script on its own**

```
python which-chrome/which_chrome.py
```

```
1b2c3d4e-0000-4000-8000-aaaaaaaaaaaa   | Personal        | jane@example.com
5f6a7b8c-0000-4000-8000-bbbbbbbbbbbb   | Work            | jane@acme.example
(Claude extension not connected)       | Guest           | (no Google account)
```

Add `--json` for machine-readable output.

## How it works

The trick is that the mystery number is not random. The Claude in Chrome extension stores a fixed
`deviceId` in the local storage of each Chrome profile, and Chrome itself keeps the list of profiles
with their signed-in account in a file called `Local State`.

```
Chrome "Local State"            extension storage, per profile
  profile -> name + email         profile -> deviceId
            \                       /
             \                     /
              which_chrome.py joins the two
                        |
        deviceId | profile | email
                        |
   the skill matches it against list_connected_browsers
                        |
        "Work · jane@acme.example" instead of "Browser 2"
```

The skill then follows four simple rules: name given, select it; name missing, ask once with real
account labels; one browser only, use it and say which; wanted profile offline, say so.

## Privacy

The script reads two things and nothing else: the profile list in `Local State`, and the extension's
`deviceId` in each profile. It does not touch passwords, cookies, history or bookmarks. It writes no
file and sends nothing anywhere. The output stays in your terminal and in your conversation with Claude.

If you fill in the fallback table, remember it then contains your email addresses: keep that copy
out of public repositories.

## Limits

- Tested on Windows. The macOS and Linux paths are in the code but untested.
- A profile only gets a `deviceId` after the Claude extension has connected at least once in it.
- The script relies on the extension's internal storage format, which can change without notice.

## License

[MIT](LICENSE)
