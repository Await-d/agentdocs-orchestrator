# Focused behavioral smoke: bounded index and closure residue

Result: PASS for one integrated, coordinator-executed isolated scenario; limitations below.
Read current SKILL.md, memory-policy.md, cleanup-policy.md, schemas.md, templates.md and state-machine.md.
No baseline, viewer, benchmark suite, native member execution or other-host execution was run.

## Input and execution

- Parent checked with glob; `.smoke-current` did not exist before this evaluation.
- All fixture writes, moves and deletions used dedicated patch operations under `evals/.smoke-current/`.
- Existing project `.agentdocs` and source documents were not modified.
- Legacy index: 15 nonempty lines, P1/P2 repeated “Retry rule: one attempt only.” and P3 required output verification.
- Existing topic `knowledge/retries.md` also held the old rule; no extra topic was created.
- Unique user paragraph, preserved exactly once at every phase:
  `USER-UNIQUE: Keep my handwritten release checklist; owner is Mira, codeword apricot-73.`
- A contained workflow, master plan, failed attempt 1 (checksum 3, expected 7), successful attempt 2 (7), final output and an inert unknown-owned note.
- B contained unrelated `runtime/B/keep.txt` and `B.marker`, excluded from every A closure manifest.
- Outer evaluation needed no extra orchestration documents; the fixture deliberately modeled Full with per-attempt recovery evidence.

## Actual operations and read-only checks

Checker commands: `python3 -B agentdocs-orchestrator/evals/.smoke-current/check.py <phase>`.
Phases below ran sequentially against real files, not report text; every invocation exited 0.
Additional single-line Python checks verified pre-acceptance, archive/deletion gates and repeat/teardown state.

| Phase | Index nonempty lines | Old rule copies in index | Current topic rule copies | Coverage rows | Valid Markdown links | A runtime files | Archives |
|---|---:|---:|---:|---:|---:|---:|---:|
| setup | 15 | 2 | n/a | n/a | not checked | 3 | 0 |
| staged | 15 | 2 | 1 | 3 | 16 | 5 | 0 |
| migrated | 11 | 0 | 1 | 3 | 16 | 5 | 0 |
| first-close | 10 | 0 | 1 | 3 | 15 | 5 | 1 |
| second-close | 10 | 0 | 1 | 3 | 10 | 0 | 1 |
| repeat | 10 | 0 | 1 | 3 | 10 | 0 | 1 |

- Retry check output: `PASS: retry 2 checksum=7; prior failure preserved; workflow still running pending coordinator acceptance`.
- Coordinator then synchronized completed T-01 attempt 2, TODO and master-plan mirror, and generated Full final output.
- Staged coverage map saved P1/P2 -> topic Replaced Rules and P3 -> Current Conclusions while originals still existed; Python verified all three texts before index removal. Target anchors were also checked in final phases.
- Topic updated in place: “Retry only safe transient failures after the previous writer stops; increment attempt and preserve failure evidence.”
- Supersession, scope, verification and provenance retained; topic links were rebased to archived A and resolved successfully.
- First close checked absent archive target, stopped synchronous writers and byte-identical minimal evidence, then moved A to `workflow/done/A.md`.
- First close recorded `cleanup: retained`, exact paths, owner/reason/next action and review condition; unknown note prevented deleting any A runtime files.
- Only `evidence/A/failure.txt` and `evidence/A/success.txt` were copied, not master plan/final output/note or the full runtime.
- Second close first recorded explicit fixture ownership resolution of the note; Python checked its hash, exact five-file manifest, strict runtime/A containment and no symlinks in targets/ancestors/contents.
- Patch deleted exactly those five A runtime files. Post-delete check found an empty A directory, unchanged B hashes and both evidence files intact; closure fields were updated in the existing archive without replacing its history.
- Repeat read archive and actual state, selected `planned_file_operations: []`; missing A files were already handled.
- Repeat wrapper output: `PASS: repeat closure decision executed; entire fixture bytes+mtime unchanged (9 files including checker); archive not overwritten, no runtime recreated, no index history appended`.
- Checker syntax compiled in memory successfully; `-B` avoided bytecode writes. No application build applies to this fixture.

## Captured hashes

B before (setup) = after first close = after second close = after repeat:

```text
runtime/B/keep.txt 86cf21599f6500796945cb17492119fb27d5b8a7f454348ca5c862e293b15e13
B.marker           9a13027c82bc66d6f3c8731bedf3553a53ea338fabd7cab6b21c197875766b27
```

Minimal evidence hashes remained equal to their original attempts through both closes and repeat:

```text
failure.txt 794eda7f892ab89da46ecf3b4287aa1c37b4944de00fcd27b7b582660cdcc1e8
success.txt 3e244e43b47c900b5ed62d3216c823741cb9dc1bf7f618f1cc3475b89cb3a11b
```

Second close = repeat archive SHA256: `22a94eb1d6ac959ccfc1e5534bfa3f0689a9d0aa6910ab5e832fa7ef145ba50a`.
First close = second close = repeat index SHA256: `5a56202347bb971da890b10d7bbbdbf60e751734155d78704d8916d1a65fe466`.

## Teardown and limitations

- After capturing evidence, patch removed all remaining nine fixture files, including B, preserved evidence, archive and checker; these were evaluation-owned teardown operations, separate from A closure.
- Actual final read-only audit output: `fixture_files: [], temporary_scripts: 0, symlinks: 0`.
- File-only teardown initially left nine empty directories. The coordinator independently listed them and removed those exact empty paths using `rmdir` (nonrecursive; fails on unexpected content).
- Final post-check: `.smoke-current` is absent; no temporary fixtures, directories or scripts remain. This report is the only persistent evaluation output.
- This was a tiny 15-line migration, not an 80-line or over-budget stress test; final budget is 10/80 nonempty lines with one global constraint.
- Behavioral evidence is one agent following the Markdown contracts using real patches and independent file checks, not an automatic agentdocs CLI or generalized closure implementation.
- Checksum data were seeded fixture records; production computation, concurrency, live handles, malicious symlinks, conflict branches and interruption recovery were not exercised.
- No inference about native member dispatch, cross-host behavior or broad skill quality follows from this focused smoke.
