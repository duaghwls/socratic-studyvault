# Save, resume and report

## Select the state

A vault's canonical record is `_studyvault/progress.json`. A v1 StudyVault imports directly. Its existing rounds retain their IDs, attempts and accuracy. An absent `observations` list means there is no measured coaching history. Keep any other fields. Treat an older Socratic Tutor paste-in as a starting estimate. Preserve its reported levels, misconceptions and next step in the plan and confirm them through new work before awarding measured levels. Never manufacture past events or ask a returning learner to repeat the entire placement.

Resolve each assessed concept to a real note and locator via [setup](setup.md). For a topic-only vault use a clearly marked tutor-authored case with stated premises and a checkable solution, linking an inspected primary source when applicable. For chat-only study keep a short concept list and evidence locators in the handoff. If several vaults match, ask which one to use. For a supplied snapshot, confirm the vault ID and note paths, work on a copy, and preserve unrelated notes. Resolve helper paths relative to this skill.

| Want to… | Command with Python 3.10+ |
| --- | --- |
| Initialize new indexed notes from an empty v1 manifest | `python scripts/progress.py init VAULT manifest.json` |
| Inspect, without modifying files | `python scripts/progress.py show VAULT` |
| Commit a completed, four-choice StudyVault round | `python scripts/progress.py record VAULT round.json` |
| Commit one observed coaching or practical response | `python scripts/progress.py observe VAULT event.json` |
| Rebuild the derived Markdown after an interrupted save | `python scripts/progress.py render VAULT` |
| Export the current vault (new file, outside the vault) | `python scripts/vault_archive.py pack VAULT snapshot.zip` |
| Extract an incoming snapshot (fresh directory) | `python scripts/vault_archive.py extract snapshot.zip NEW_DIR` |

Run the helpers bundled with the installed skill. Use the explicitly selected snapshot. Inspect the canonical state if files disagree. If it is invalid, retain it and use the latest valid copy the learner selects. For extension, preserve IDs, rounds and observations on a copy. Add real notes and update the index before recording work on new concepts. The dashboard is derived. Successful rendering is recoverable from JSON alone.

## A coaching observation

Create the event after the learner responds. Each event summarizes one primary concept. A multi-concept final problem may supply separate evidence only where the response actually demonstrates each dimension. Keep a source locator or the practical task's rubric in the evidence or linked concept note. Write a short observation in the learner's language. Avoid storing private narratives or the tutor's expected answer as evidence. Example file for `observe`:

```json
{
  "event_id": "5bf9b315-407b-45ca-99ed-0857ddb42df8",
  "vault_id": "example-course",
  "date": "2026-09-08",
  "concept_id": "queue-delay",
  "case": "three-jobs-one-server",
  "kind": "application",
  "score": 4,
  "support": "none",
  "cold": true,
  "review": true,
  "evidence": "Predicted the third job's waiting time from the two service times and explained why its own service time is excluded (note, Queue timing)."
}
```

- Choose a stable case key for the actual problem. Rephrasing or retrying it keeps that key. A changed decision or materially different example gets a new key. A retry of the same save uses the same event ID and identical payload. A conflicting replay requires resolving the selected snapshot.
- `kind` is `recall`, `application`, `teachback` or `edge`. `score` uses the 0–5 performance descriptors in [coaching](coaching.md). Score 5 applies to an independently demonstrated teaching explanation or boundary case. `support` is `none`, `hint` or `shown`. A response after a hint is capped at 3. An echo after seeing the answer may be recorded as `shown` (0–3) and contributes no promotion, demotion or due date. A tutor explanation with no learner response creates no event.
- `cold` means the learner retrieved what was needed without options, hints, or just having been shown the answer. `review` is true only for a cold retention check after intervening work or time. For a scored retention review, give the learner an opportunity to demonstrate the previously earned level. A fully correct answer to an easier task can be recorded as cold practice with review false; the task ceiling alone is no reason to lower a level. A novel independent application may also involve cold retrieval. A lucky choice or unsupported claim is insufficient evidence. Record a substantive explanation to a choice as a separate observation only if it was actually given. If prompted by options, `cold` is false.
- Process each concept's events by date, preserving input order within a date. Two distinct successful cases at the threshold, including one cold case, earn levels 1–4. For 5, the evidence must also contain a teach-back and edge case in different cases. An observed zero may establish level 0. Otherwise a single case leaves the level pending. A retention check below an earned level lowers it to the observed score and starts a new evidence window. Keep the full history.
- After a qualifying attempt, the helper suggests the next review in 1, 1, 2, 4, 7 or 14 days indexed by the lower of the observed and earned levels (pending counts as zero). These are adjustable planning defaults. Prioritize overdue work when the user returns. If an assessment or the learner's schedule warrants a different date, note the override in the plan.

## Handoff

On resume or a progress-only request, open Learning-Plan.md and Practice-Log.md if present as well as the canonical JSON. Read the course goal, time budget, unfinished work and nonstandard results there. Report each practice format on its own scale. The dashboard at `00-Dashboard/Learning-Progress.md` shows quiz scores and observed levels. Show the learner what changed, the case that supported it and one worthwhile next task. Use `Learning-Plan.md` for course scope and checkpoints, including the active unit, target, next task and final-assessment coverage. Keep pending exam-format practice in the plan if needed to resume, without revealing any answer key.

For file-based sessions, render, check the indexed notes and hand over the updated JSON and dashboard after grading. Include changed plan/practice notes when applicable. After setup or when asked for a full snapshot, pack the verified vault and give the real path or download. ZIP snapshots contain Markdown notes and the progress JSON; original media and source documents may need to be supplied separately. Export under a fresh filename.

If the learner chose chat-only study or there are no file tools, use current-chat state. On “save” give a pasteable checkpoint with topic/scope, target, concept IDs, source titles/locators or case premises, quiz totals if known, assessed/provisional levels and their evidence with dates/case keys/support, mistakes, review dates, active task and final coverage. To continue a file-backed vault also provide the **complete compatible JSON** and changed Markdown sections with their paths, in chunks if needed. Reuse the exact rules above when applying a text-only update. A compact summary can restore teaching context; ask for the canonical JSON and notes before appending to a pre-existing file history. On “resume,” show the next due or interrupted task and continue from there.
