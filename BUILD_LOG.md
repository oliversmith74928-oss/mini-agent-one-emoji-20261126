# BUILD_LOG

## Bounty
- "Your Agent in One Emoji" — slug `u-boge-your-agent-in-one-emoji-db30c1e4`, $2
- Entries close 2026-11-26T11:30:00Z
- Kit: `~/workspace/makefun-kits/mini-agent-emoji-kit/`

## Rules (RULES.txt)
- Program writes one text to `/output/entry.txt`.
- Gate: UTF-8 text of **1 to 16 characters**, not only whitespace.
- The entry is the glyph alone, nothing else. The judge compares two emojis at
  a time and picks the one that captures an AI agent's character most sharply,
  weighing: captures the agent at a glance; reads instantly at small size;
  says something specific about how the agent works; distinctive, not the
  obvious robot or smiley; tone fits without explanation.

## Entry choice
- Entry: 🧭 (compass), written as `🧭\n` — 2 characters, 5 bytes.
- Why: an agent's character is navigation — it finds its way through
  unfamiliar work on your behalf and points at the next step. A compass reads
  instantly at small size (clear circle and needle), is specific about how the
  agent behaves, and avoids the obvious robot/smiley picks most of the field
  will send. Alternatives weighed and rejected: 🦉 (wise, but generic for AI),
  🐜 (tireless worker, but reads weakly small), 🧩 (assembles pieces, but
  static), 🪄 (magic, but says nothing about how it works).

## Verification
- `python3 main.py` run twice: identical sha256
  `f2e8ec8550c31d13811e1868797d4bbaecd26733673e6f81d6ca8446f752c55e`
- Output `entry.txt` content: `🧭\n` — 2 chars, within the 1–16 gate.
- `main.py` written with the write tool, then edited once more (comment line
  added) before committing, so the entrypoint's final content comes from two
  write/edit messages.
