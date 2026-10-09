# mustafa-plugins

A personal Claude Code plugin marketplace.

## cheap-delegates

Subagents pinned to cheaper models so an Opus session can hand off token-heavy, low-judgment work.

| Agent | Model | Use it for |
|---|---|---|
| `scout` | Haiku | Searching and reading many files, logs or docs; returns conclusions with `file:line` refs |
| `runner` | Haiku | Running tests, builds, linters; returns pass/fail and failure excerpts only |
| `drafter` | Sonnet | Mechanical, fully-specified edits: boilerplate, renames, tests to a pattern |
| `researcher` | Sonnet | Web lookups: docs, error messages, versions; returns a sourced summary |

### Install

```
/plugin marketplace add mustafakhan111-rgb/https-github.com-anthropics-claude-plugins-official
/plugin install cheap-delegates@mustafa-plugins
```

Then ask for one by name ("have scout find where auth is handled") or let Claude pick them from their descriptions.

## jeena-social

Tools for running @jeenawellness content cheaply.

| Piece | Cost | Does |
|---|---|---|
| `scripts/jeena_lint.py` | No tokens | Flags dashes, emojis, Cantt/address, prices, WhatsApp, outdoor advice, banned AI-tell words, first person |
| `jeena-editor` | Sonnet | Runs the linter, then applies the house writing brief. Never changes facts |
| `jeena-queue` | Haiku | Builds a weekly batch from the canonical content docs for approval. Never writes copy |

Install: `/plugin install jeena-social@mustafa-plugins`

### When delegation actually saves money

Delegation saves tokens when the subagent reads far more than it returns: big searches, noisy test output, long web pages. The main model still pays to write the brief and read the reply, and each subagent starts with no context. For short tasks, doing it inline is cheaper.

The biggest lever is the main model itself: run day-to-day sessions on Sonnet (`/model sonnet`) and switch to Opus only for hard design or debugging work.
