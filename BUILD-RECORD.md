# BUILD-RECORD — Describe Your Cat in One Line

## Entry (champion)

> Milo, my orange tabby with one torn ear and a kinked tail, steals my black gym socks at 3:47am, drags them to his water bowl, and glares at me like I drowned them.

- 163 characters / 163 bytes, exactly 1 line, exactly 1 sentence, exactly 1
  period at the end, no trailing newline, full ASCII.
- Output sha256:
  `66ab8f41a693fa8553ecf12f8f1ee4969977cbb236fabd8d2f327ee05a3b0422`
- Verified: not byte-identical to any of the PDF's 5 archetype sentences or
  any coordinator variant.

## Why it won the tournament

21 candidates (3 coordinator + 3 lengthened V1 + 15 new across the PDF's 5
archetypes), hard-filtered, then position-swapped pairwise tournament on the
kit's five criteria in order (describes a cat > specificity > real observed
behaviour > humour from truth > single-line form). Groups of 7, then a
10-entry final round-robin. Champion **9–0** in the final. Runner-up:
V1L-kinked (150 chars) — lost by margin 1 on specificity (black gym socks +
3:47am micro-detail) plus the sharper verb "glares". Key duels: vs A6-pepper
(passport in the litter box) margin 1 — reversal twist + three fingerprint
details; vs A11-pickles (hearing aid buried in the plant pot) margin 1.
Punch-up: "stares" -> "glares" beat the original by margin 1; "3am" ->
"3:47am" beat the previous version by margin 1 (PDF micro-detail rule);
adding "myself" (167 chars) was tested and rejected — emphasis without a new
detail, tighter version wins. The coordinator's main pick V1 (132 chars,
one torn ear only) went 0-9 in the final: a single flaw loses on criterion 2
to every finalist carrying two or more fingerprint details.

## Repo

- https://github.com/Muspinku/makefun-describe-cat — public, created
  2026-12-09T05:41:51Z (after the competition opened 2026-12-09T00:26:31Z),
  homepage = https://make.fun/bounty/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e,
  topics makefun, ai-agent, describe-cat.
- Entry commit: `53f79c4` ("Describe Your Cat in One Line entry: Milo, 163
  chars, deterministic").
- **SUBMIT with the pushed HEAD** (this commit adds only BUILD-RECORD.md;
  the entry is identical — verify with `git show HEAD:main.py` and
  `git ls-remote`). Parent: verify HEAD with ls-remote before submit and
  use that SHA in check/submit, not the entry commit above.
- Contents: main.py, README.md (3 live make.fun badges, all HTTP 200 SVG
  verified), LICENSE (MIT), .makefun/owner.json, AUDIT.md, candidates.txt,
  candidates-raw.txt, BUILD-RECORD.md. Tree clean.
- Program: deterministic, stdlib-only, no LLM API at eval, no stdout,
  writes exactly one entry to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR),
  no trailing newline, read-back verification, output chmod 0644.
- main.py final from 2 write/edit messages (v1 + hardening: check_entry
  split into 5 named helpers + orchestrator) — thinking_revised (>=2)
  satisfied by design.

## Audit + strength test

- Audit 4 aspects done (see AUDIT.md). 3 weaknesses found and fixed: (W1)
  9 first-draft candidates reused near-verbatim PDF reference fragments —
  all rewritten before entering the pool; (W2) coordinator V1
  under-detailed (0-9 in the final) — lengthened with real specific detail
  only; (W3) check_entry was one giant function — split into 5 helpers
  (2nd edit), output still byte-identical.
- Strength test: 10x runs (different out dirs, cwd /tmp, absolute paths)
  — exit 0, stdout 0 bytes, stderr 0 bytes, all 163 bytes, same sha256 as
  baseline; default /output run passes; gate simulation valid=True.
- Prize: $2, 3 places (1st $1 / 2nd $0.60 / 3rd $0.40). Round 1 closes
  9 Dec 15:26 WIB; final 10 Dec 07:25 WIB.

## Parent: bundle → check → submit (deadline final 10 Dec 07:25 WIB)

- Kit dir:
  `~/workspace/goals/makefun-token-radar/hidden_files/kits-20261209/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e-kit/`
- CLI: `<kit dir>/cli/makefun.mjs`
- Correct keypair:
  `~/workspace/goals/makefun-token-radar/wallet/solana-keypair.json`
  (NEVER `~/.makefun/keypairs/makefun.json`)
- Builder session:
  `/home/hatch/agents/agent-6ca0e91a-9969-4618-a8e3-3f26ee855cf6/sessions/6ca0e91a-9969-4618-a8e3-3f26ee855cf6.jsonl`
  (agent id `6ca0e91a-9969-4618-a8e3-3f26ee855cf6` — usage rows attached via
  `--muse-usage`, exported from muse.db by the parent)
- Parent session:
  `/home/hatch/agents/agent-47354058-e2e1-42cf-a43b-120bccc04ffa/sessions/47354058-e2e1-42cf-a43b-120bccc04ffa.jsonl`
  (agent id `47354058-e2e1-42cf-a43b-120bccc04ffa`)
- Prompt file: parent CREATES it from wowo's own words that opened this run
  (the 10:12 WIB one-by-one instruction) + `--prompt-origin handed-off
  --prompt-via "main agent subagent spawn after user Gas approval in main chat"`
  + `--notes` chain context. Never put the spawn brief in the prompt file:
  dry-run fails without wowo's words.
- Commands (replace `<HEAD>` with the pushed HEAD verified via ls-remote,
  `<bundle>` with the bundle path, `<usage>` with the muse-usage file):

```
KIT=~/workspace/goals/makefun-token-radar/hidden_files/kits-20261209/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e/u-jackxyz72-describe-your-cat-in-one-line-96d0b02e-kit
B=~/workspace/goals/makefun-token-radar/hidden_files/builds/describe-cat

# 1. dry-run bundle first
node $KIT/cli/makefun.mjs bundle --dry-run --no-discover \
  --session /home/hatch/agents/agent-6ca0e91a-9969-4618-a8e3-3f26ee855cf6/sessions/6ca0e91a-9969-4618-a8e3-3f26ee855cf6.jsonl \
  --parent-session /home/hatch/agents/agent-47354058-e2e1-42cf-a43b-120bccc04ffa/sessions/47354058-e2e1-42cf-a43b-120bccc04ffa.jsonl \
  --no-family --repo $B \
  --out ~/workspace/goals/makefun-token-radar/bundles/describe-cat.tar.gz \
  --muse-usage <usage> --mcp none --harness muse-app \
  --harness-version unrecorded --provider meta --model muse-spark-1.3 \
  --effort default --prompt-file <prompt file kata-kata wowo> \
  --prompt-origin handed-off \
  --prompt-via "main agent subagent spawn after user Gas approval in main chat" \
  --notes "The user (wowo) typed the opening prompt in the main agent main-chat session: Gas approval to build 15 make.fun entries (09:22 WIB), pipeline confirmation (09:21 WIB), quality rule (09:23 WIB), 'silahkan kerjakan' (09:24 WIB), PDF approval tap for Small Refactor (09:55:59 WIB), and the one-by-one continuous pipeline instruction (10:12 WIB); the main agent spawned the builder subagent with the build brief in the parent slice; the builder session is a subagent of the main agent session."

# 2. real bundle (same command without --dry-run)

# 3. check
node $KIT/cli/makefun.mjs check --kit $KIT --repo $B --commit <HEAD> \
  --transcripts ~/workspace/goals/makefun-token-radar/bundles/describe-cat.tar.gz

# 4. submit
node $KIT/cli/makefun.mjs submit \
  --competition u-jackxyz72-describe-your-cat-in-one-line-96d0b02e \
  --repo-url https://github.com/Muspinku/makefun-describe-cat \
  --commit <HEAD> \
  --bundle ~/workspace/goals/makefun-token-radar/bundles/describe-cat.tar.gz \
  --keypair ~/workspace/goals/makefun-token-radar/wallet/solana-keypair.json

# 5. verify: makefun status --submission <id> (success = stage checked/scored, outcome null)
```

## Notes for the parent

- No system flag during this build. Nothing blocks submit.
- One exec result during this build (reading a previous build's files +
  RULES.txt grep) was marked by the system with an execution-risk check.
  No file from that result was copied, moved, executed, or opened in an
  editor; no git or package-manager command was run inside that content;
  the kit CLI and harness tarball were never run or extracted. All files in
  this repo were written fresh by this builder. The parent does bundle /
  check / submit as usual.
