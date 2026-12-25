# Blue Archive RU — статус v13.5

`v13.5` — актуальная полная сборка перевода для Steam Global (английская версия игры): массовая чистка типографики и непереведённых терминов по всему корпусу поверх v13.4. Источник смысла, структуры и тегов — только `EN`.

## Состав данных

| Датасет | Файл | Строк/элементов |
|---|---|---:|
| Сюжет (`ScenarioScriptDBSchema`) | `data/story_ru.jsonl.gz` | 225 501 |
| Интерфейс (`LocalizeDBSchema`) | `data/ui_ru.jsonl.gz` | 20 883 |
| Дополнительные таблицы (15 таблиц) | `data/extra_ru.jsonl.gz` | 109 148 |

Дополнительные таблицы:

| Таблица | Элементов |
|---|---:|
| CharacterDialogDBSchema | 12 333 |
| AcademyMessangerDBSchema (MomoTalk) | 16 363 |
| LocalizeEtcDBSchema | 11 369 |
| LocalizeSkillDBSchema | 30 951 |
| CharacterDialogEventDBSchema | 8 563 |
| CharacterDialogSubtitleDBSchema | 6 920 |
| CharacterVoiceSubtitleDBSchema | 7 807 |
| ScenarioCharacterNameDBSchema | 3 933 |
| LocalizeErrorDBSchema | 428 |
| TutorialCharacterDialogDBSchema | 302 |
| LocalizeGachaShopDBSchema | 3 610 |
| LocalizeCharProfileDBSchema | 6 048 |
| CharacterDialogBattlePassDBSchema | 75 |
| MinigameJankenVoiceDBSchema | 51 |
| CharacterDialogEmojiDBSchema | 395 |

## Что исправлено в v13.5

Относительно v13.4 изменено **3 423 строки** (сюжет — 2 300, интерфейс — 9, дополнительные таблицы — 1 114). Относительно v13 изменено/добавлено **14 964 строки** (сюжет — 8 201, интерфейс — 678, дополнительные таблицы — 6 085).

- **Типографика по всему корпусу:** 420 строк с заиканием вида «Т - ты» → «Т-ты»; 2 220 строк с хвостовыми пробелами; 99 строк с пробелом перед закрывающей кавычкой и 2 — перед «)»; 72 заголовка без пробела после «;»; 34 вхождения «И.о.» → «и.о.» в середине предложения; 45 форм «чертеж» → «чертёж»; 26 «Сигурэ» → «Сигуре».
- **Статы и термины в навыках:** `ATK` → `АТК` (285 строк), `DEF` → `ЗАЩ` (89), `target` → `цели` (9), `This'll Hurt, Y'know` → «Будет больно, знаешь ли» (20), `Thermite Punch!` → «Термитовый удар!» (17), `Buddy Up With Ibuki Today!` → «Сегодня подружись с Ибуки!» (10), `Heater` → «Обогреватель», `Water Cloud` → «Водяное облако» (10), `Emergency Vehicle No. 11` → «Машина экстренной помощи №11» (20), `Aiding Mindset` → «Настрой на помощь» (14), `Sales` → «Продажи» (10), `Shellflower` → «Цветок-ракушка» (24); `Please refer to the pack details below.` → «Подробности набора смотрите ниже.» (10); «(Recipient's Name)» → «(Имя получателя)», «(Your Name Here)» → «(Ваше имя)».
- **Грамматика:** 10 исправлений рода в репликах о Сэнсэе (решил, сделал, сказал, проснулся, должен, был).

## Проверки

- Размер собранной БД v13.5: **427 458 564** байта.
- SHA256: `ce849ff22fde586ab4e2aa70038072c18be14bd02d2466a3fc658288523ac883`.
- CRC32: `0x56979e10` — совпадает с оригиналом.
- `PRAGMA integrity_check`: `ok`.
- Сборка из чистой оригинальной английской базы (`tools/apply_translation.py` с `data/*.jsonl.gz`):
  - сюжет 225 501/225 501, UI 20 883/20 883, доп. таблицы 109 148/109 148, пропусков — 0, `no_refs` — 0;
  - CRC32 совпал, `integrity_check = ok`.
- Детерминированные проверки всего корпуса (355 532 строки): `global_hard = {}`.
- Структурные регрессии changed/new относительно v13: `chg_prot` = 19 — все 19 являются легитимной локализацией имён говорящих внутри `[log=...]` (включая «Сигурэ» → «Сигуре»); `chg_num` = 2, `new_no_cyr` = 56 — прежние разрешённые исключения.
- Guard-правила (канон, падежи, род, опечатки, слепые замены, написания имён) по всему корпусу: **0 срабатываний**.
- v13.1 прошла независимую проверку полного пакета в Google AI Mode: **`VERDICT: PASS`**. Изменения v13.2–v13.5 проверены детерминированными воротами и guard-правилами.
- **Живой тест в игре не проводился** (запуск игры выполняется только отдельно, вручную).

## Хэши файлов данных

| Файл | Размер | SHA256 |
|---|---:|---|
| `story_ru.jsonl.gz` | 13 249 318 | `41781fe8ae49632fd241fdd2fef631ab41c24356cb7afebcaf563e482a752bc9` |
| `ui_ru.jsonl.gz` | 1 131 034 | `155013d580824f5b6c094d3600b7280ad365a4dc84f29e3ee7c891cd5d4ce95f` |
| `extra_ru.jsonl.gz` | 3 734 447 | `bab3e16f2ebf9b2e6e0d40de245a5ce15cfc68f838eda5dd83347e8461f7e758` |
| `glossary_ru.tsv` | 130 919 | `d46ea5ff7dcbd3fd0fe8a66d28e96b0d9d8e92cbefbeaecb17ec9356aba25deb` |

Актуальные хэши и счётчики также лежат в `data/manifest.json`.

## Исключения и остаток

- `LocalizeSkillEffectDBSchema`, `LocalizeSkillNewDBSchema` — только тестовые/`Dummy`-строки и служебный мусор.
- Сохранены без перевода: хэштеги, коды, обозначения типов оружия (`SR`, `AR`, `SG`, `MG`, `HG`, `RL`, `GL`), аббревиатуры `EX`, `HP`, `AP`, `Blu-ray`, `MomoTalk`, римские цифры и т.п.
- В `data/` нет `ExcelDB.db`, игровых файлов и ключа SQLCipher.
