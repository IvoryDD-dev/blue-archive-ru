# Blue Archive RU — статус (v11 ship candidate)

## Текущее состояние
- **DB v11 (ship candidate):** `work/ExcelDB_v11_staged13.db` (не тестировался в игре; запуск игры только по явному разрешению пользователя)
- **База staged:** `work/qa/v8_lv1uxovr/staged_v13/` (scenario) + `work/export/ui.jsonl.gz` (UI source)
- **Предыдущий checkpoint:** DB v10 (`work/ExcelDB_v10_staged12.db`, Stage 1)

## Метрики (staged_v13 / DB v11)
- Scenario total: 417,497
- Diff vs staged_v12: 6,033 rows (5,521 selection Phase A + 512 plain Phase B/manual/reverify)
- Scenario strings applied in DB v11: 224,093 (rows 223,846, groups 3,352)
- UI strings replaced: 21,312 (map 15,345)
- Delta DB v11 vs v10: +5,918 strings / +5,918 rows
- `no_cyr_lat`: 1,296
- `body_en_leftover`: 1,328
- `untranslated_full`: 1,267
- `mixed_en` (cyr + >=3 latin words outside tags): 68
- Structural: hangul=0, gender_paren=0, tag_mismatch=0, wa_value_mismatch=0, newline_mismatch=0

## Качество / потолок (честно)
- Переводимый корпус: ~99.4% покрыт (по applied/translated метрике staged+DB).
- Общий потолок с учётом EN-only/KO-command-only: ~96.8–97% (оценка; зависит от определения "translatable").
- Known ceiling: строки с KO commands-only / отсутствующим KO смыслом получают EN-fallback; качество ограничено EN.
- 676 partial selection rows оставлены EN (не применены), чтобы не создавать mixed RU/EN.

## DB integrity
- CRC: `0x56979e10` (match)
- `PRAGMA integrity_check`: `ok`
- SHA256 (v11): `692BB3BFB3E57B83ADCFD144B9448500C043FFECB8F9145F1756290C185FC6AE`
- Size: 408,297,476 bytes
- v10 SHA256: `545EDE93944F3574670AA62AC057161F9FC90BB0BBA52858B107E6D9F4FCFFB7`

## Что вошло в v11
- Stage 1: hangul-2166 scope clean (staged_v12 / DB v10 checkpoint)
- Stage 2 Phase B: 507 applied (494 + 13 retranslate/manual/preserve)
- Stage 2 Phase A selection: 5,521 full rows applied, 676 partial left unapplied
- A4: 138 preserve (128 rows completed) + residuals documented
- reverify79 (Phase B residual, new KO-priority prompt): +18 applied
- fb_tool fix: multiline FB strings (`\n`) теперь извлекаются/патчатся (критично для selection)

## Manual queue (post-release)
- Файл: `work/manual_queue_v11_final.jsonl` (deduped)
- Сводка: `work/manual_queue_v11_final_summary.json`
- Итого: 1,598 items (61 multi-category overlap)
- Категории: partial_selection_unapplied 676, plain_untranslated_other 484, stage1_residual_candidate 156, selection_other 134, mixed_en_whitelist 68, verify_manual 55, phase_b_residual 18, stage1_not_done 5, ko_commands_only 2
- Примечание: `stage1_residual_candidate` = исторические non-preserve verdicts из Stage 1 проходов; требует сверки (часть могла быть исправлена позже).

## Не сделано / блокеры
- **Game test не запускался** (требуется явное разрешение пользователя). До game test ship не финализировать.
- 676 partial selection rows не применены (EN fallback).
- ~1.3k no_cyr_lat residual + mixed/verify residuals требуют ручного/точечного post-release прохода.
- GitHub push не выполнен в этой среде (git не был доступен в PATH); файлы подготовлены локально.
