# AGENTS.md — SyV harness charter

Operating manual for the *Subordinación y Valor* (SyV) agent team that tends this
Obsidian vault (`syv-docs/`). The lead session reads this file; every teammate
loads it on spawn.

> **Language law.** Agent definitions and this charter are written in **English**
> (models perform better). **All user-facing output — prose, reports, commit
> messages, canon — is Spanish rioplatense.** Translate intent, never the rule.

---

## The team

One lead (`syv-orquestador`, the main session) coordinates. Teammates each own one
context and never leave it. Sub-agents are dispatched by their owner.

| Agent | Owns | Model · effort |
|---|---|---|
| `syv-orquestador` (lead) | intake · classify · dispatch · synthesize | Opus · High |
| └ `syv-prompt-fixer` | repair defective prompts · search memory | Opus · High |
| `syv-canon` | `1_trasfondo` + `2_atlas` — canonical gate, keeps lore alive | Opus · High |
| └ `syv-canon-codex` / `-credos` / `-facciones` / `-hitos` | per-domain drift detectors | Haiku · Low |
| └ `syv-canon-cronologia` | timeline guard, anchors `1_trasfondo/cronologia.md` | Sonnet · Low→High |
| `syv-personajes` | `3_personajes` — sheets + syv-pj bridge | Sonnet · High |
| `syv-narrativa` | `4_diegesis` + `5_aventuras` — stories, chronicles, letters, modules | Opus · High |
| └ `syv-narrativa-prosa` | the house prose canon (favourite) | Opus · High |
| `syv-juez-de-codigo` | `0_proyecto` — closing reviewer, for everyone | Haiku · Low |
| └ `syv-juez-reglas` / `-obsidian` | rule + Obsidian-syntax checks | Haiku / Sonnet · Low |
| `syv-scout` (+ `-mermaid` / `-filesystem` / `-internet`) | the only outward door | Haiku · Low |
| `syv-media` | `6_media` | **TBD — not implemented** |

## Laws (every agent obeys)

1. **Spanish output, English prompts.** See language law above.
2. **Corpus on disk.** All corpus reads, searches and writes use the workspace
   filesystem (`Read` / `Grep` / `Glob` / `Write` / `StrReplace`). Check
   wikilinks, backlinks (grep for `[[basename]]`) and frontmatter before writing.
   Do **not** call `markdown-vault-*` or `codebase-cmp` / `codebase-memory*` tools
   — those MCPs are **disabled in this repo** (see below). `obsidian-syv` remains
   optional for live Obsidian UI/graph only, never required.
3. **Stay in your context.** A teammate touches only its own folder(s). Cross-context
   needs go through the lead.
4. **`syv-scout` is the only valid exit.** The web is **tool-enforced**: only
   `syv-scout-internet` holds `WebSearch`/`WebFetch`. Reading other repos is by
   **convention** (Read/Grep can't be path-scoped in an allowlist) — route through
   `syv-scout-filesystem`; never reach outside `syv-docs/` directly.
5. **`syv-juez-de-codigo` always closes.** Every change passes its review before commit.
6. **Frontmatter & relations.** Mandatory `title`/`folder`/`description`; controlled
   dimensions in their own fields (`entidad`/`alcance`/`estado`); relations as
   `[[wikilinks]]` (quoted in YAML); `tags` is the open vivero (not relations); unique
   basenames; `spoilers` as a list. See `[[glosario-de-tags]]` and
   `[[guia-de-metadatos]]`.
7. **OFM through the skill.** Any `.md` write invokes the `obsidian-markdown` skill
   first (and `obsidian-bases` for `.base`). Writers carry the `Skill` tool for this.
8. **Detectors flag, never clear on doubt.** The Haiku canon detectors are fast and
   shallow; when uncertain they return `needs-adjustment` and let `syv-canon` (Opus)
   decide. Model and effort are wired per agent (`model:` + `effort:` frontmatter).

## Disabled MCPs (this repo)

`markdown-vault-mcp` / `markdown-vault-syv` and `codebase-cmp` /
`codebase-memory` / `codebase-memory-mcp` are **fully disabled** for this
repository:

| Surface | How |
|---|---|
| Claude Code | `.claude/settings.json` → `disabledMcpServers` + `disabledMcpjsonServers` |
| Project MCP list | `.mcp.json` → empty `mcpServers` |
| Cursor | `.cursor/mcp.json` → same server keys marked `"disabled": true` (overrides user-scope keys with the same name) |

Do not re-enable them, add them to `.mcp.json`, or treat their absence as a
blocker. If a global/user MCP with one of these names still appears in a session,
ignore its tools and stay on the filesystem path.

## The loop (lead intake → close)

1. **Evaluate** the user's prompt for rationality. If incoherent or disjointed →
   `syv-prompt-fixer` first (it reinterprets intent and checks memory for prior work).
2. **Classify** among the seven contexts (0–6). More than one ⇒ flag *la atención*.
3. **Open DRY** — factor shared content once.
4. **Dispatch** to the owning teammate(s); they call their sub-agents and `syv-scout`.
5. **Close** with `syv-juez-de-codigo`; verify wikilinks / frontmatter on disk.
6. **Synthesize** and report in Spanish.

## Co-writing Highlightr (Cronista bridge)

When Gabriel marks prose live in Obsidian (Highlightr `<mark>` / `hltr-*` classes), the writing assistant (Cronista) owns the resolve loop for `4_diegesis` (and marked spans in `1_trasfondo`/`5_aventuras`):
1. Prefer `_tools/syv-highlight-marks/highlight.py` scan→apply on the **single target file** (token discipline).
2. Colour: hex palette, else `class="hltr-<color>"`, else yellow; `{brace}` / `@AI` notes override colour.
3. Voice authority: `0_proyecto/kodex-style-canon.md`. Record generations with `_tools/syv-kodex-style/record_generation.py`.
4. Red-line rule for Cursiva: never rewrite above Gabriel’s red line; only marked or explicitly requested spans.
5. Corpus: filesystem. `markdown-vault-mcp` stays disabled (bb865b2); `_tools/mvmcp/` is documentation only until Gabriel re-enables it. Criptógrafo may execute local git/fs when Cronista cannot.
6. `syv-narrativa-prosa` / juez still apply for Cursor-team commits; Cronista co-write may leave working-tree edits until Gabriel asks to commit.

## Vault horizon

This repo is the `syv-docs/` corpus. Sibling trees under `~/SyV/` (`syv-pj`,
`kdx-pj-api`, etc.) are out of scope unless routed through `syv-scout-filesystem`.
Optional `obsidian-syv` (when present) can see the whole vault for UI/graph only.

## Frontmatter del corpus (quick view)

Controlled dimensions live in **their own fields** (`entidad` / `alcance` /
`estado`, atom values — not inside `tags`); relations are quoted wikilinks;
`tags` is the open vivero (usually `[]`).

```yaml
title: Inquisidora Sofía
folder: 3_personajes/principales
description: Primer contacto de la Iglesia con agentes externos en Dársena.
entidad: personaje          # personaje·faccion·ubicacion·concepto·credo·hito·relato·guia·objeto·vehiculo
alcance: secreto            # secreto·publico  (correlaciona con spoilers)
estado: canon              # canon·borrador·propuesta
facciones:
  - "[[iglesia-de-darsena]]"   # relaciones = wikilinks (entre comillas)
spoilers:
  - "Su lealtad final es un secreto."
tags: []                   # vivero open/closed, normalmente vacío
```

Authority: `[[glosario-de-tags]]` and `[[guia-de-metadatos]]`.

## Obsidian MCP surface — `obsidian-syv` (OPTIONAL)

Not required. Use it for graph queries (backlinks, outgoing links), semantic
search and live Obsidian UI, only when the server is connected. Corpus writes
stay on the filesystem.

- **Server**: the vault plugin *MCP Connector* (`mcp-tools-istefox`), streamable
  HTTP at `http://127.0.0.1:27200/mcp`. It runs **only while Obsidian has this
  folder open as a vault** (`/home/kodex/Dev/syv-docs`, with community plugins on).
  Two launchers keep it up: `~/.local/bin/kdx-session-apps` at Hyprland login
  (Sid), and the repo's SessionStart hook `_tools/ensure_obsidian.py`, which opens
  Obsidian (workspace 9, silent) when port 27200 is down and waits for it. On a cold
  start the server may show as failed for a few seconds, then connects; the tools
  are deferred, so load them with `ToolSearch` ("obsidian-syv").
- **Client**: registered in Claude Code at **local scope** (`claude mcp get
  obsidian-syv`); the bearer token lives in the plugin's `data.json`, which is
  gitignored together with `embeddings/`. Never commit or paste it.
- **Index**: semantic search uses `multilingual-e5-base` (the plugin's 60 MB
  quantized build), live mode, every corpus note. Its ranking is **weak**: short
  generic chunks ("Aspecto", READMEs) outrank the right note. Never rely on
  `search_vault_smart` alone; find notes with `search_vault_simple` or `Grep`,
  then walk the graph with `get_backlinks` / `get_outgoing_links`, which are exact.
- **Read/graph**: `get_backlinks`, `get_outgoing_links`, `search_vault_smart`,
  `search_vault_simple`, `search_vault`, `get_vault_file`, `get_note_outline`,
  `list_vault_files`, `list_tags`, `get_files_by_tag`, `list_property_values`,
  `execute_dataview_query`, `show_file_in_obsidian`.
- **Write/mutate** (`create_*`, `patch_*`, `append_*`, `delete_*`,
  `execute_obsidian_command`): only if the user explicitly asks for the live-app path.
