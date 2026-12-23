# Build Log (Blue Archive RU)

## DB v10 (checkpoint)
- Base: `work/ExcelDB_v2_orig.db` (clean)
- Source staged: `work/qa/v8_lv1uxovr/staged_v12/`
- Result: `work/ExcelDB_v10_staged12.db`
- CRC: `0x56979e10` (match) | integrity_check: `ok`
- SHA256: `545EDE93944F3574670AA62AC057161F9FC90BB0BBA52858B107E6D9F4FCFFB7`
- Size: 407,650,308 bytes
- Scope: Stage 1 hangul-2166 PASS (structural/semantic clean in scope), hangul_global=0
- Game test: NOT RUN (permission not granted)

## DB v11 (Stage 2 Phase A+B+A4+reverify79) — ship candidate
- Base: `work/ExcelDB_v2_orig.db` (clean, always rebuild from clean original)
- Source staged: `work/qa/v8_lv1uxovr/staged_v13/` (+ `work/export/ui.jsonl.gz` as UI source)
- Script: `build_staged_v13.py` (fb_tool-based FlatBuffer string replacement + CRC restore)
- Result: `work/ExcelDB_v11_staged13.db`
- CRC: `0x56979e10` (match) | integrity_check: `ok`
- SHA256: `692BB3BFB3E57B83ADCFD144B9448500C043FFECB8F9145F1756290C185FC6AE`
- Size: 408,297,476 bytes
- Applied: scenario strings 224,093 / rows 223,846 / groups 3,352; UI strings replaced 21,312 (map 15,345)
- Delta vs v10: +5,918 strings / +5,918 rows
- Game test: NOT RUN (permission not granted)

### v11 fix (critical)
- Symptom: first v11 build applied only +315 vs v10 despite 6,032 JSONL row diffs.
- Root cause: Phase A selection rows are stored as multiline FB strings in `ScenarioScriptDBSchema` blobs (e.g. `[s3] ...\n[s4] ...`), but `fb_tool.find_string_refs()` rejected them because `s.isprintable()` is false for `\n`. `extract_strings()` returned 0 for those blobs, so patcher skipped them.
- Evidence: rowid 233142 blob contained the EN selection block; relaxed check found 5 locale strings.
- Fix: `bluearchive/fb_tool.py` printable check changed to `all(c.isprintable() or c in '\n\r\t' for c in s)`.
- Verification after fix: DB rowid 233142 == staged_v13 (`[s3] "Ни за что!"\n[s4] "Лучшая модель во всём Кивотосе не должна сомневаться в себе!"`), 10/10 Phase A sample DB==JSONL, 20/20 untouched regression OK.

### Stage 2 content included in staged_v13
- Phase B (plain no_cyrillic, 572 scope): 494 applied + 13 additional (retranslate81/manual/preserve) = 507 applied; residual reverified with new KO-priority prompt.
- Phase A selection (6197 rows, 12489 segments): 5521 full rows applied (all segments clean), 676 partial rows left unapplied (fully EN, no mixed RU/EN).
- A4: 781 segments verified (138 preserve / 632 retranslate / 8 manual / 3 error); 128 rows completed by A4 preserves.
- Hard-gate/verify fixes: `#na;` corruption/missing checks; verify prompt updated for KO-priority.

### Known residuals (not applied / manual queue)
- 676 partial_selection_unapplied (fully EN in staged)
- 484 plain_untranslated_other
- 134 selection_other
- 2 ko_commands_only
- 68 mixed_en_whitelist (cyr+latin mixed, review)
- 55 verify_manual (A1-A4)
- 18 phase_b_residual (from residual file; overlap with no_cyr_lat categories)
- 156 stage1_residual_candidate (historical non-preserve verdicts; needs reconciliation)
- 5 stage1_not_done
- Deduped manual queue: `work/manual_queue_v11_final.jsonl` (1598 items, 61 multi-category overlaps)

### Safety
- No game files/DBs/secrets published. No in-game test run.


## DB v11.1 (mixed_en defects + borderline fixes) — ship candidate
- Base: `work/ExcelDB_v2_orig.db` (clean)
- Source staged: `work/qa/v8_lv1uxovr/staged_v14/`
- Script: `build_staged_v14.py`
- Result: `work/ExcelDB_v11_1_staged14.db`
- CRC: `0x56979e10` (match) | integrity_check: `ok`
- SHA256: `E7503D611B30B74A2D2CB7BB857CFC14868862F75A18690EF9CB2F4816B62398`
- Size: 408,297,476 bytes
- Applied: scenario strings 224,093 / rows 223,846 / groups 3,352; UI strings replaced 21,312
- Delta vs v11: 17 rows fixed (13 mixed RU/EN selection defects + 4 borderline title/name rows). Applied count unchanged because rows were already non-original.
- Verified in DB: 17/17 OK (including 147741/147742 identical pair).

### v11.1 fixes
- 13 defects: 47994,49078,74168,77643,80411,81456,82097,86352,101887,102424,128856,128524,128574 (KO-priority; DeepSeek-reviewed revisions applied: 49078 s8 ответственность, 86352 s4 no EN-drift, 77643 s7 "Значит,...", 101887 s4 "у нас всё равно найдётся способ помочь", 128574 s12 "со мной нормально").
- 4 borderline: 147741/147742 "по дороге ко Дворцу Дракона" (localized), 368929/369213 full RU episode titles.
- 47994 addressee confirmed Kanna (female) -> "вернулась" kept.

### Notes
- A mistaken rebuild command briefly overwrote `ExcelDB_v11_staged13.db` filename from staged_v13 (same source) before v11.1 build; v11.1 built to `ExcelDB_v11_1_staged14.db`.
- Game test: NOT RUN.


## DB v11.2 (tag/brace safety fixes) — ship candidate
- Base: `work/ExcelDB_v2_orig.db` (clean)
- Source staged: `work/qa/v8_lv1uxovr/staged_v15/`
- Script: `build_staged_v15.py`
- Result: `work/ExcelDB_v11_2_staged15.db`
- CRC: `0x56979e10` (match) | integrity_check: `ok`
- SHA256: `7283387F0FF73A8DAAFFE5CF539904B2F1D1364147D11E107C606DB7C9273DC3`
- Size: 408,297,476 bytes
- Applied: scenario strings 224,092 / rows 223,845 / groups 3,352; UI strings replaced 21,312
- Diff vs v11.1 (staged_v14): exactly 7 UID.

### v11.2 fixes (DeepSeek-reviewed)
- 6878: reverted `[ДА/НЕТ]` -> `[YES/NO]` (engine placeholder safety; KO uses `< YES / NO >`)
- 105575: reverted `<СИСТЕМА>` -> `<SYSTEM>` (engine/system marker; KO uses `<SYSTEM>`)
- 199708,336548,343781,320475: removed stray trailing `}` (our typo; EN clean)
- 31497: reverted `<Система Оптимус Зеркало>` -> `<Optimus Mirror System>` (KO-priority proper name; KO/EN use EN name)

### Notes
- 31497 now matches EN source exactly, so applied-string count decreased by 1 vs v11.1 (expected).
- 95 other angle-bracket display/localized annotations remain (KO-faithful display in sampled cases: 24668/24686/53975/54312); documented, not ship blocker per DeepSeek.
- Game test: NOT RUN.
