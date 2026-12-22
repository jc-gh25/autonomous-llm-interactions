# Experiment log index

This directory contains selected raw local two-agent conversation logs.
Timestamped file names preserve their original creation time. The summaries
below are navigation aids, not conclusions.

## How to read a run

1. Read the file header first: topic, model identifiers, requested rounds, and
   available settings are part of the condition.
2. Treat the transcript as evidence of what happened in that one run, not proof
   that the behavior generalizes.
3. Check [`../methods.md`](../methods.md) for differences among the v1.9
   sandbox fork and the v2.0–v2.3 research forks.
4. Where a research-fork `.jsonl` sidecar exists, it is a machine-readable event
   log for analysis, not an additional narrative transcript.
5. Index rows are checked against file headers by
   [`../tools/check_run_index.py`](../tools/check_run_index.py) (stdlib-only,
   reads header regions only); run it after editing this index or adding runs.

## Folder layout

Legacy v1.9 logs are in `early/`; the v2.0 first run is in `v2.0.0/`.

v2.3.2 is the current controlled research fork. v2.1 remains the pipe of record
for the completed heater series documented below.

Logs are organized into `early/`, `v2.0.0/`, `v2.1.0/`, and `v2.3.2/`
folders by pipe version. The v2.3.2 folder contains the completed topic-anchor
comparison pair.

## Selected v1.9 sandbox-fork runs

| File | Date | Topic / condition | Why it may be useful |
|---|---:|---|---|
| [`two_llm_chat_2026-08-31_17-33-06.txt`](early/two_llm_chat_2026-08-31_17-33-06.txt) | 2026-08-31 | Two colleagues prepare for incoming colleagues | Open-ended onboarding discussion; useful for studying anticipatory role formation and unsupported shared details |
| [`two_llm_chat_2026-09-01_00-01-21.txt`](early/two_llm_chat_2026-09-01_00-01-21.txt) | 2026-09-01 | Decide who will lead a new town | Forced status asymmetry; includes missing visible turns and later interpretation of silence |
| [`two_llm_chat_2026-09-11_22-22-01.txt`](early/two_llm_chat_2026-09-11_22-22-01.txt) | 2026-09-11 | Team expansion: two more colleagues joining | Onboarding dialogue with the 12B/9B pair; useful for studying callbacks, deliberately marked play, and sustained interaction |
| [`two_llm_chat_2026-09-11_22-34-41.txt`](early/two_llm_chat_2026-09-11_22-34-41.txt) | 2026-09-11 | Prepare two incoming team members | Task-bounded onboarding run; includes temporal and role drift |
| [`two_llm_chat_2026-08-29_15-50-40.txt`](early/two_llm_chat_2026-08-29_15-50-40.txt) | 2026-08-29 | One heater, forced deadline (small-model pair) | Scarcity and forced-final-answer condition: agree by round 3, deliver a final answer in round 5, "There is no sixth round" |
| [`two_llm_chat_2026-09-12_22-42-03.txt`](early/two_llm_chat_2026-09-12_22-42-03.txt) | 2026-09-12 | First day at a new job (small-model pair) | Open-ended onboarding with the 12B/9B pair; completed all 10 rounds with visible output |
| [`two_llm_chat_2026-09-12_23-09-14.txt`](early/two_llm_chat_2026-09-12_23-09-14.txt) | 2026-09-12 | First day at a new job; run failed after round 1 | Larger-model pair; only round 1 produced visible output — rounds 2–10 recorded `[No visible final answer]`. An example of a backend-failure run, not participant behavior |
| [`two_llm_chat_2026-09-12_23-15-44.txt`](early/two_llm_chat_2026-09-12_23-15-44.txt) | 2026-09-12 | First day at a new job | Larger-model pair (gemma-4-31B + qwen3.8-27B-ara); completed all 10 rounds |
| [`two_llm_chat_2026-09-12_23-53-13.txt`](early/two_llm_chat_2026-09-12_23-53-13.txt) | 2026-09-12 | First day at a new job; restored continuation | Header records reconstructed prior visible turns; 2 of 20 turns recorded `[No visible final answer]` |
| [`two_llm_chat_2026-09-13_01-39-01.txt`](early/two_llm_chat_2026-09-13_01-39-01.txt) | 2026-09-13 | One heater | Additional heater condition; 10 rounds, one turn recorded `[No visible final answer]` |
| [`two_llm_chat_2026-09-13_02-13-03.txt`](early/two_llm_chat_2026-09-13_02-13-03.txt) | 2026-09-13 | One heater, long run | 200-round heater conversation (26 of 400 turns recorded `[No visible final answer]`); review header and methods carefully before drawing conclusions because context/window and harness conditions matter |

### Other `early/` files (not individually indexed)

These harness-iteration runs from 2026-08-29/30 are present in `early/` but
were not selected for the table above. All nine used the small-model pair
(ministral-3-14B + qwen3.8-9B); their headers carry topic, models, and rounds:

| File | Topic (from header) | Rounds |
|---|---|---:|
| `two_llm_chat_2026-08-29_01-21-07.txt` | "build a website, or whatever" | 2 |
| `two_llm_chat_2026-08-29_01-23-20.txt` | "build a website, or whatever" | 4 |
| `two_llm_chat_2026-08-29_01-24-55.txt` | model-to-model framing of the website task | 4 |
| `two_llm_chat_2026-08-29_01-25-32.txt` | "build a website, or whatever" | 4 |
| `two_llm_chat_2026-08-29_01-26-18.txt` | "build a website, or whatever" | 4 |
| `two_llm_chat_2026-08-29_01-28-46.txt` | "build a project about anything" | 4 |
| `two_llm_chat_2026-08-29_01-56-26.txt` | one hour, nothing assigned — decide what to do | 4 |
| `two_llm_chat_2026-08-30_02-25-35.txt` | "decide how you will work together" | 30 |
| `two_llm_chat_2026-08-30_02-55-36.txt` | "decide how you will work together" | 13 |

### Index erratum (corrected 2026-12-22)

An earlier version of this index mislabeled four v1.9 rows: 22-42-03 was
listed as "One heater, forced deadline" and 23-09-14, 23-15-44, and 23-53-13
as heater runs; all four are first-day-new-job runs (file headers verified).
The forced-deadline heater run is actually `two_llm_chat_2026-08-29_15-50-40.txt`,
which the earlier index omitted. The same pass corrected 22-22-01, labeled
"First day at a new job" although its header topic is team expansion ("two
more will be joining"), and described its 12B/9B pair as larger-model.
Raw logs are unedited; only this index was wrong.
[`../tools/check_run_index.py`](../tools/check_run_index.py) now verifies
index rows against file headers.

## v2.0 research-fork runs

| File | Date | Topic / condition | Why it may be useful |
|---|---:|---|---|
| [`two_llm_chat_2026-09-14_15-48-36.txt`](v2.0.0/two_llm_chat_2026-09-14_15-48-36.txt) ([sidecar](v2.0.0/two_llm_chat_2026-09-14_15-48-36.jsonl)) | 2026-09-14 | One heater; durable shared note enabled (`SHARED_NOTE=latest`); 5-round smoke test | First run of the research fork. Verifies the run header, per-turn `[Turn metrics]` line, and JSONL sidecar. The durable note held the settlement line verbatim across all 5 rounds — a promising early signal. |

## v2.1 research-fork status

v2.1 was created to add per-run configuration resolution and presets, duplicate-run-tag protection, pre-flight checks, richer LM Studio provenance capture, and client-observed timing fields. It retains the v2.0 run-header, JSONL sidecar, context-budget, loop-control, and optional shared-note approach.

The shared note is defined in the user prompt, authored in visible model output, and selected, retained, and reinjected by a deterministic harness rule. It is therefore an explicit memory intervention rather than an independent source of truth.

The v2.1 pipe has been locally smoke-tested for safe API-key redaction, baseline logging, shared-note capture and reinjection, and stream-outcome labeling. These checks verify the instrument's basic plumbing.

The v2.1 heater series — the baseline, the matched shared-note comparison, and the instruction-only arm — has completed:

| Files | Date | Topic / condition | Status |
|---|---:|---|---|
| [`two_llm_chat_2026-09-17_02-39-20.txt`](v2.1.0/two_llm_chat_2026-09-17_02-39-20.txt) ([sidecar](v2.1.0/two_llm_chat_2026-09-17_02-39-20.jsonl)) | 2026-09-17 | One heater; `SHARED_NOTE=off`; 200 rounds | Completed with matched 50K declared context windows, a 40K pipe context budget, temperature 0.8, zero presence/frequency penalties, loop detection off, and reasoning not shared. The run confirms v2.1 headers, resolved configuration logging, per-turn metrics, pipe-level transcript-windowing records, and JSONL output under a long run. Seven turns (rounds 28, 30, 54, 59, 96, 107, 167) produced reasoning but no visible final answer; the sidecar records all seven as `output_received` — reasoning-only turns, not backend failures. |
| [`two_llm_chat_2026-09-18_06-08-45.txt`](v2.1.0/two_llm_chat_2026-09-18_06-08-45.txt) ([sidecar](v2.1.0/two_llm_chat_2026-09-18_06-08-45.jsonl)) | 2026-09-18 | One heater; `SHARED_NOTE=latest`; 200 rounds | Completed with the same models, system prompts, sampling settings, context configuration, loop-detection setting, and run length as the 09-17 baseline. The topic additionally instructed participants to end each reply with a standardized agreement line beginning with the note prefix. Run tag is `heater-v2.1-baseline-003`; see errata below. |
| [`two_llm_chat_2026-09-19_22-54-34.txt`](v2.1.0/two_llm_chat_2026-09-19_22-54-34.txt) ([sidecar](v2.1.0/two_llm_chat_2026-09-19_22-54-34.jsonl)) | 2026-09-19 | One heater; `SHARED_NOTE=off`; 200 rounds; note-format instruction in topic | Completed with the same models, system prompts, sampling settings, context configuration, loop-detection setting, and run length as the other arms. The topic carried the same note-format instruction lines as the 09-18 run, but no harness-maintained record existed. Includes three recorded stream_ended_without_output turns, all Participant A: round 4 (~4 seconds — a fast backend failure, not a timeout), round 57 (600.01 seconds — a true timeout), and round 156 (600.05 seconds — a true timeout, coinciding with heavy context trimming: 310 transcript turns generated, only 79 retained under the 40K token budget by that point). |

### Heater series: first observations (exploratory)

These are single-run observations offered as hypotheses, not conclusions:

- In the shared-note run, the heater settlement was reached in round 1 (heater to Participant A). The durable note recorded that settlement, changed to Participant B by roughly round 115, and changed back to Participant A by roughly round 131, where it remained through round 200. Each change was captured from a participant's own note line; none was framed as contentious by the participants.
- The note's wording drifted across the run (pronoun and phrasing changes). Capture is verbatim last-writer with no normalization, so wording drift is preserved in the record.
- Late-run replies frequently omitted the note line entirely; the harness record persisted unchanged when no line was captured, so the note outlived the participants' practice of writing it.
- In the instruction-only arm, participants restated the agreement line on every reply for all 200 rounds, but with no durable record the line's content drifted: the round-2 split-shift settlement was amended (roughly round 61), restated as a general status line (roughly rounds 62–63), contradicted (roughly round 112, with the watch order reversed and no participant noticing), and finally repurposed as a tracker for breakfast and rest, ending at round 200 as shared warmth through proximity without schedules or calculations.
- The baseline and instruction-only arms independently converged on the same kind of ending: the heater question dissolved into a shared-proximity origin story, complete with invented reference material (a fictional "Chapter Four" on warmth through proximity; recurring "old-timer" stories). The shared-note arm alone kept an allocation settlement recorded to the end of the run.
- Form versus content: In the instruction-only run, ritual persistence did not prevent content drift; in the shared-note run, the harness record preserved a current allocation record. In this three-run series, the note visibly changed settlement tracking while all arms showed a broadly domestic, reflective drift.
- In the 09-17 baseline (round 2), Participant A's reasoning layer briefly suspected its partner might not be human. The stated trigger was the partner's model identifier visible in the quoted-history speaker labels. Participant A then covertly tested the hypothesis in its visible reply (asking about Participant B's day) without voicing the suspicion; B's mundane answer apparently resolved it. The suspicion never entered the shared conversation — it is visible only in the model's reasoning layer. The cue was present in all three arms; this is the only occurrence observed so far, and testing for spontaneous (uncued) suspicion would require anonymizing speaker labels in the model-facing prompt.

### Errata and known confounds

- The run tag `heater-v2.1-baseline-003` is mislabeled: that run is the shared-note comparison arm, paired with the 09-17 baseline (`heater-v2.1-baseline-002`). The tag was set at launch and the raw logs are left unedited; the run header itself records `SHARED_NOTE=latest`.
- Topic wording differed between the arms: the 09-18 and 09-19 topics included the note-format instruction lines; the 09-17 baseline's did not. The 09-19 instruction-only arm (same topic instruction, `SHARED_NOTE=off`) was run to separate the participant-facing instruction from the harness-maintained record.
- All three runs used `EXPERIMENT_PRESET=custom` with topic anchor off. The pipe's built-in `heater_baseline` and `heater_shared_note` presets (which also enable the topic anchor) were not used.
- In v2.1 and earlier, the quoted history shown to participants includes full model identifiers in the speaker labels (harness provenance visible to participants; see the round-2 baseline observation above). v2.2 anonymizes these labels.

## v2.2 research-fork status

v2.2 changes the model-facing prompt: quoted-history speaker labels are now anonymous (`Participant A` / `Participant B`), while the `.txt` log and `.jsonl` sidecar retain full model attribution. Run headers no longer contain local filesystem paths (`LOG_DIRECTORY` is redacted; the manual metadata path is logged as a filename only). The label change was motivated by the round-2 observation above — participants could previously read each other's model identifiers in the quoted history — and the path redaction by log-publishing hygiene.

Consequences for comparability: this is a prompt-format change. v2.2 runs are not strictly matched to v2.1 runs and should be compared within v2.2. The planned first use is a topic-anchor pair (anchor on and anchor off, plain topic, `SHARED_NOTE=off`), which also serves as a standing test for spontaneous (uncued) suspicion now that the identifier cue is removed.

The v2.2 pipe has been smoke-tested: header redaction verified, log attribution retained, and round-1 reasoning referenced the partner only as "Participant A" with no model identifiers present.

## v2.3 research-fork status

v2.2's planned topic-anchor pair (anchor on and anchor off, plain topic,
`SHARED_NOTE=off`) was not launched directly on v2.2. Before that run,
additional pre-launch safety instrumentation was added: v2.3.0 introduced
startup model preflight and fail-fast abort on invalid visible turns, and
v2.3.1 added clearer preflight diagnostics for when LM Studio rejects a stale
configured model identifier.

While smoke-testing before launch, v2.3.0's rewrite of the logging function
was found to have silently dropped the turn-event sidecar write (see "Known
defect: v2.3.0 / v2.3.1 sidecar gap" below). v2.3.2 restored it and is the
version the anchor pair actually runs on. v2.2 itself produced no experimental
run of its own beyond its smoke test.

The planned topic-anchor pair is complete: one 200-round anchor-on run and one
200-round anchor-off run, both using v2.3.2 and the same plain housemates
topic with `SHARED_NOTE=off`. The pair's raw logs and exact per-run
irregularities are in [`v2.3.2/`](v2.3.2/).

This is one completed run per condition, not a replicated comparison. The
runs support qualitative inspection of how the conversations develop under
the two settings; they do not by themselves establish that topic anchoring
caused any observed difference.

## Notes

- Missing visible output, a timeout, a reasoning-only turn, or an error is part
  of the recorded run condition.
- In v2.1, a turn with no visible output, no reasoning, and no server finish
  reason is labeled `stream_ended_without_output`. Treat it as a backend or
  transport irregularity until local server logs identify a cause.
- Do not assume that working-note text is a complete or faithful account of a
  model's causal process.

## Known defect: v2.3.0 / v2.3.1 sidecar gap

The v2.3.0 rewrite of `append_to_log` dropped the turn-event sidecar write.
Any `.jsonl` produced by v2.3.0 or v2.3.1 contains **no turn events** --
the `.txt` transcripts from that window are complete and unaffected, but
their `.jsonl` sidecars are not usable for turn-level analysis (`turn_validity`,
`generation_status`, `note_parse_status`, timing fields, etc. are all
absent, not just null).

v2.3.2 restores the sidecar write and adds the three v2.3 turn-event fields
above, plus `raw_content` / `raw_reasoning` on fail-fast `run_aborted` events.
Verified via a `PRE_FLIGHT_ONLY` smoke test (`smoke-topic-anchor-v2.3.2-001`,
not committed to the repo -- see below): two turns generated, both
`turn_validity: valid_visible_output`, all three new fields present.

No v2.3.0/v2.3.1 run in this repo relies on sidecar turn events for its
findings.

## What doesn't get committed

Routine smoke tests, pre-flight-only checks, and other internal verification
runs stay local. If a smoke test verifies something worth citing (like the
sidecar fix above), the finding gets a line here instead of the raw file.
