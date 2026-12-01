# Changelog

Commands, configuration, and output schemas may evolve during 0.x development. Entries
before 0.2.0 record development checkpoints.

## 0.3.0 — AutoTLDR becomes PanTLDR — unreleased

- Breaking: the product is PanTLDR (D-058). Install `pantldr`; the commands are `pantldr`
  and `pantldr-mcp`, the import package `pantldr`, and `pantldr[...]` the extras. Releases
  through 0.2.2 stay on PyPI as `autotldr`.
- Breaking: configuration lives in `~/.config/pantldr/config.toml` and `.pantldr.toml`;
  rerun `pantldr setup`. Environment variables are `PANTLDR_*`, watch artifacts go under
  `.pantldr/`, MCP task state under `$XDG_STATE_HOME/pantldr`, and record schemas,
  manifests and the extension factory use the `pantldr` prefix. Nothing reads the old names.
- Breaking: the MCP tool is `pantldr_summarize`, and the PanCode Agent Plugin, its server
  and its Agent Skill are `pantldr`.
- The Agent Plugin ships an Agent Skill that asks the server for evidence, so the host's
  model writes the cited answer and no second model is configured (D-059). A root
  `.mcp.json` declares the same server for Claude Code.
- Removed the Stage 2 role benchmark, the Stage 5 synthesis benchmark, the alpha
  acceptance corpus and the alpha-session evaluator; their results stay in the decision log.

## 0.2.2 — Apache-2.0, maintained under PanStudio — 2026-11-26

- AutoTLDR is now licensed under the Apache License 2.0, copyright PanStudio. It was MIT
  through 0.2.1. The wheel and sdist carry `LICENSE` and `NOTICE`, the package metadata
  declares `License-Expression: Apache-2.0`, and the release bundle ships `NOTICE`.
- The repository moved to <https://github.com/PanStudio/autotldr>. The PyPI name stays
  `autotldr`; releases publish from that repository through PyPI Trusted Publishing.
- The PanCode pack declares `Apache-2.0`, ships `NOTICE`, points its homepage and
  repository at PanStudio/autotldr, and launches `uvx --from autotldr==0.2.2`.

## 0.2.1 — published through PyPI Trusted Publishing — 2026-11-25

- Releases are published by `.github/workflows/publish.yml`: a `v*` tag push checks that
  the tag equals the package version, runs the acceptance suite, builds and audits the
  artifacts, and uploads them over OIDC after the owner approves the `pypi` environment.
- The Tier-3 rebuild test compares a rebuilt `safety.sqlite` by schema, rows and page size,
  so a runner whose SQLite lays out cells differently still passes. The UTF-8 wire and
  structured budget tests no longer depend on the runner's temporary path or user config.
- The PanCode pack launches `uvx --from autotldr==0.2.1`.
- The README states that AutoTLDR is on PyPI and shows the PyPI install.

## 0.2.0 — any OpenAI-compatible inference server — 2026-11-25

- Replaced the LM Studio-only loopback transport with one OpenAI-compatible HTTP client.
  Configure `base_url`, `name`, optional `api_key_env`, and `timeout_seconds`; http and
  https servers anywhere on your network work, including authenticated gateways (D-056).
- `autotldr setup --base-url URL [--model ID] [--api-key-env NAME]` checks the server's
  `/models` catalog. `--model ID` on an ordinary run overrides the configured model name.
- Response validation now ignores server-specific extras and requires only the fields
  that carry authority: the configured model identity, a `stop` finish, one assistant
  message, and no refusal or tool call. Reasoning channels are hashed, never cited.
- Model-run records are `autotldr-model-run-v3`; detail profiles are v2 and no longer cap
  the configured request timeout.
- Breaking: `[model] endpoint` and `runtime` are replaced by `base_url`; rerun
  `autotldr setup --force`. The MCP error code is now `MODEL_UNAVAILABLE`.
- Archived the frozen Stage 5 synthesis benchmark's live run, which depended on the
  removed ZBook transport; its policies and freeze reproduction remain.
- `autotldr-mcp` and `autotldr mcp` accept `--refuse-hidden-sources`, which refuses a
  source whose resolved path passes through a dot-named entry below its root, including
  through a visible symlink. Deferred tasks keep the setting they were created with (D-057).
- Added a PanCode pack in `pancode/`: it launches `autotldr-mcp` through
  `uvx --from autotldr==0.2.0`, rooted at the home directory with hidden sources refused,
  and classes `autotldr_summarize` as read. See `pancode/README.md`.

- Corrected spreadsheet dependencies using native formula tokens: strings and function
  names cannot invent cell references, quoted sheet names retain their identity, and ranges
  include populated interior cells. Unresolved reference forms become addressed findings.
- Bounded workbook package/XML processing and native cell expansion, including renamed XML
  parts, merged regions, hyperlinks, and sparse worksheets at Excel's maximum address.
- Made watch cache reuse depend on product policy as well as source bytes. Failed files,
  failed roll-ups, and missing artifacts are retried; failed members appear in the roll-up.
- Bounded snapshot copying and watch hashing when local files grow during acquisition;
  successful watch artifacts must match the bytes whose hash was recorded.
- Bound deferred MCP execution and persisted task access to their original source
  authority, and contained malformed JSON without stopping the stdio server.
- Updated the live benchmark evaluator to read inert Markdown omission records while
  preserving the historical framing and frozen evaluation artifacts.
- Removed quadratic prefix-set storage and repeated projection work from exact budget
  rendering without changing selection or omission semantics.
- Corrected checkout onboarding, clarified byte budgets, and made CI use locked
  dependencies and retain test/build evidence.

## 0.1.1 — audited private-alpha checkpoint — 2026-08-31

- Made ordinary product runs fail closed on ambiguous local-model identities, malformed
  provider responses, unavailable selected models, and unsupported synthesis envelopes.
- Added a measured same-name spreadsheet disposition that drops unqualified claims which
  confuse a derived formula with an independent constant, while leaving the frozen Stage 5
  evaluation path unchanged.
- Made file, URL, collection, watch, Python, MCP, and Agent Skill entry points converge on
  the same detail, fallback, output-inference, validation, and root-boundary semantics.
- Split logical crawl-page limits from physical HTTP-request limits, reserved the root
  request across discovery redirects, and made request accounting visible and exact.
- Hardened HTML, Markdown, ANSI, and PDF output against hostile source controls, raw HTML,
  forged Markdown structure, unsafe link destinations, and misleading no-cite links.
- Preserved every omitted unit and statement origin in no-cite source maps while keeping
  presentation records origin-free and machine drop records unchanged.
- Corrected compact LaTeX extraction, linked-HTML text handling, scalar path acquisition,
  dynamic command naming, source-type labels, and unsupported-URL diagnostics.
- Expanded adversarial coverage across setup, model discovery, acquisition, synthesis,
  rendering, output inference, MCP configuration, and installed integration surfaces.

## 0.1.0a1 — first-user alpha candidate — 2026-08-31

- Ordinary CLI, watch, product Python API, and MCP runs use one configured local-model
  prose policy; deterministic representation is an explicit evidence mode.
- Added `brief`, `standard`, and `deep` product profiles that jointly control bounded model
  evidence, claim allowance, generation allowance, and human evidence presentation. Claim
  allowances are ceilings rather than verbosity targets.
- Added strict layered TOML configuration, local model discovery, setup, configuration
  introspection, runtime-derived format reporting, and a completion-probing doctor.
- Separated OpenAI catalog rows from active LM Studio instances so setup and invocation
  cannot trigger implicit model loading.
- Qualified no-reasoning synthesis for LM Studio and reject responses unless the runtime
  reports an empty reasoning channel and zero reasoning tokens.
- Removed the unused setup endpoint choice: the alpha runtime address is fixed and recorded,
  not presented as a setting that users can meaningfully change.
- Added bounded 60/90/120-second synthesis deadlines for brief/standard/deep while keeping
  provider timeout controls out of ordinary onboarding.
- Withheld uncitable findings from product claim input while preserving them as gaps, and
  added audited fail-closed dispositions for four measured authority errors: unsupported
  signature behavior, measurement units, composed number-unit quantities, and structured
  identifiers absent from cited content.
- Reorganized human output around cited claims, source outcomes, supporting native
  evidence, relationships, gaps, references, and an explicit presentation/selection audit.
- Added the public `summarize_product()` API.
- Root-scoped MCP now defaults to the same local prose pipeline and returns the actual JSON
  artifact as structured content. The nonexistent A2A endpoint advertisement was removed.
- The wheel contains a version-matched Agent Skill, installable with
  `autotldr integrations skill --install DIRECTORY`.
- Release builds exclude benchmark corpora, tests, working census drafts, and agent
  endpoint placeholders. CI runs the complete warnings-as-errors suite and audits both
  distributions.
- Added an independent non-hero Tier 3 corpus builder, a four-job product acceptance
  procedure, a claim-quality rubric, and a preregistered five-user validation plan.
- Added a deterministic checksummed private-alpha bundle with a required support contact,
  participant-facing wheel installation guide, privacy-safe session template, and strict
  evaluator for the preregistered five-user release gate.

## 0.1.0.dev0 — thin Stage 1–8 engineering slice

- Implemented one addressable representation, Tiers 0–3 native extraction, bounded Tier 2
  acquisition, measured role and fusion policies, strict local synthesis, watch mode, six
  output shapes, MCP Tasks, and an Agent Skill.
- Completed the 2026-08-31 Borealis functional local-inference proof. Independent zero-CPU-
  spill residency certification remained unavailable and was not inferred.
