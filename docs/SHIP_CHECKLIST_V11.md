# Ship Checklist — v11

## Готово
- [x] staged_v13 собран (Phase B + Phase A full-clean + reverify79 + A4 preserves applied)
- [x] fb_tool фикс для multiline selection strings (`\n\r\t` printable)
- [x] DB v11 пересобран из clean `work/ExcelDB_v2_orig.db`
- [x] CRC `0x56979e10` match
- [x] `PRAGMA integrity_check` = ok
- [x] SHA256 зафиксирован: `692BB3BFB3E57B83ADCFD144B9448500C043FFECB8F9145F1756290C185FC6AE`
- [x] DB spot-check: 10/10 Phase A selection DB==JSONL
- [x] Regression: 20/20 untouched OK
- [x] Partials: 676 fully EN (no mixed RU/EN)
- [x] Manual queue собран: `work/manual_queue_v11_final.jsonl` (1598 deduped)
- [x] Build log / status docs подготовлены

## Перед ship (обязательно)
- [ ] **Явное разрешение пользователя на game test** (без разрешения игру не запускать)
- [ ] Game test 28-30 UID (после разрешения):
  - 5 critical Stage 1: 204856, 204860, 191704, 231575, 316412
  - 5 Stage 1 hangul: 76175, 133154, 229020, 186370, 192482
  - 3 Stage 1 body_en: 326725, 394913, 394915
  - 5 Phase A selection: 233142 + 4 random из Phase A applied full rows
  - 5 Phase B plain: random из Phase B applied
  - 5 untouched regression: random из not-in-diff
- [ ] Зафиксировать результат game test (pass/fail + проблемные UID)
- [ ] Решение по 676 partial selection rows (оставить EN для v11 / делать v11.1)
- [ ] Финальная сверка manual queue (особенно stage1_residual_candidate)

## После ship (post-release)
- [ ] Phase A partials: добить 676 строк (только clean segments, no blind apply)
- [ ] plain_untranslated_other 484 + selection_other 134 + ko_commands_only 2
- [ ] mixed_en_whitelist 68 review
- [ ] verify_manual 55 + phaseB residuals review
- [ ] stage1 residual candidates reconciliation

## Не делать
- Не запускать игру без явного разрешения пользователя.
- Не делать mass blind retranslate.
- Не патчить DB поверх старой DB — только из clean `work/ExcelDB_v2_orig.db`.
- Не публиковать game files/DB/секреты.


## v11.2 update (clean ship)
- DB: `work/ExcelDB_v11_2_staged15.db` (CRC 0x56979e10, integrity ok, SHA256 7283387F0FF73A8DAAFFE5CF539904B2F1D1364147D11E107C606DB7C9273DC3)
- Diff vs v11.1: exactly 7 UID (6878,105575,199708,336548,343781,320475,31497). 7/7 verified in DB.
- 31497 is intentional EN-preserve (`<Optimus Mirror System>`, KO-priority proper name).
- 94 other angle-bracket display annotations remain as KO-faithful display (documented).
- Game test: NOT RUN (user did not grant permission). v10 fallback: `work/ExcelDB_v10_staged12.db`.
