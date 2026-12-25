# Blue Archive RU — русский перевод Steam Global (v13.6)

![Blue Archive RU — русский перевод Steam Global v13.6](docs/assets/banner.svg)

[![Release](https://img.shields.io/github/v/release/IvoryDD-dev/blue-archive-ru-translation?label=release&style=for-the-badge)](https://github.com/IvoryDD-dev/blue-archive-ru-translation/releases/latest)
[![Downloads](https://img.shields.io/github/downloads/IvoryDD-dev/blue-archive-ru-translation/total?style=for-the-badge)](https://github.com/IvoryDD-dev/blue-archive-ru-translation/releases)
[![Stars](https://img.shields.io/github/stars/IvoryDD-dev/blue-archive-ru-translation?style=for-the-badge)](https://github.com/IvoryDD-dev/blue-archive-ru-translation/stargazers)
[![License](https://img.shields.io/github/license/IvoryDD-dev/blue-archive-ru-translation?style=for-the-badge)](LICENSE)
[![Site](https://img.shields.io/badge/site-ivorydd--dev.github.io-blue?style=for-the-badge)](https://ivorydd-dev.github.io/blue-archive-ru-translation/)
[![Steam Guide](https://img.shields.io/badge/Steam-Guide-1b2838?style=for-the-badge&logo=steam&logoColor=white)](https://steamcommunity.com/sharedfiles/filedetails/?id=3861909988)

**Скачать русификатор Blue Archive / русский перевод Blue Archive (Steam Global, v13.6)** — полная локализация английской Steam-версии: сюжет, интерфейс, MomoTalk, диалоги в лобби, описания событий, навыки, субтитры, профили и патчер.

**Russian translation / RU localization for Blue Archive (Steam Global, English build)** — story, UI, MomoTalk, lobby dialogues, event descriptions, skills, subtitles, profiles and patcher.

Не связан с NEXON, NEXON Games или Yostar. Все права на игру и её ассеты принадлежат их владельцам.

## Скачать

- **[Релиз v13.6 (скачать)](https://github.com/IvoryDD-dev/blue-archive-ru-translation/releases/tag/v13.6)** — архив `blue-archive-ru-v13.6.zip` (данные перевода, патчер, документация) и контрольные суммы `SHA256SUMS.txt`.
- Страница проекта: [ivorydd-dev.github.io/blue-archive-ru-translation](https://ivorydd-dev.github.io/blue-archive-ru-translation/)
- **[Руководство в Steam](https://steamcommunity.com/sharedfiles/filedetails/?id=3861909988)** — инструкция по установке и обсуждение (гайд проходит модерацию Steam).
- Исходные данные и патчер также лежат в репозитории (`data/`, `tools/`).

## Статус: v13.6 (полная сборка + аудит качества)

- **Сюжет:** 225 501 строка (`ScenarioScriptDBSchema`).
- **Интерфейс:** 20 883 ключа (`LocalizeDBSchema`).
- **Дополнительные таблицы:** 109 148 строк в 15 таблицах — MomoTalk (`AcademyMessanger`, `CharacterDialog`), диалоги в лобби, описания событий, навыки, субтитры, профили, имена, ошибки, гача-баннеры, мини-игра и реплики эмодзи-диалогов (`CharacterDialogEmojiDBSchema`).
- **v13.6 — что исправлено относительно v13:** 23 792 строки изменено/добавлено (сюжет — 15 813, интерфейс — 918, доп. таблицы — 7 061):
  - 555 новых строк: `CharacterDialogEmojiDBSchema` — 395, `LocalizeSkillDBSchema` — 110, `LocalizeEtcDBSchema` — 43, UI — 7;
  - v13.6 — массовая типографика и перевод терминов навыков: прямые кавычки → «…» (более 7 000 строк), восстановлена буква «ё» (ещё, её, пришёл, идёт, счёт и др.), 285 строк «Команда старост» с правильным регистром, 148 — «ученический совет», 115 — «Клуб дополнительных занятий», 38 — «Транс-пустынная железная дорога», 83 тире вместо дефиса, 65 многоточий, 24 исправления заиканий «Я-я»; переведены термины навыков (Abi-Eshuh → Аби-Эшух, Fan Service, Dealer → «Дилер», Furin Kazan, Travel Bag → Путевой рюкзак, May I Have Your Attention → «Прошу внимания!», HE Shell Autoloader → Автозагрузчик ОФС, Battlefield Sensations → «Боевое вдохновение», Sticky Fluid → липкая жидкость, Decaying Drum Barrel → Гниющий барабанный бочонок, Meshulash → Мешулаш, Strong Fundamentals → Крепкие основы и др.), EX-скилл/EX-навык → EX-умение (144 строки); Mindscape Bloom → «Расцвет Сознания», Knockout Pipe → «Трубка нокаута», Choice Box → коробка выбора, STEP UP → ступенчатый набор, Premium Dash → «Премиум-рывок»; 9 395 строк изменено относительно v13.5;
  - v13.5 — массовая чистка: типографика по всему корпусу (420 строк с заиканием «Т - ты» → «Т-ты», 2 220 строк с хвостовыми пробелами, 99 строк с пробелом перед закрывающей кавычкой, заголовки с «;», «и.о.», «чертёж», «Сигуре»); непереведённые термины и статы в навыках: `ATK` → `АТК` (285 строк), `DEF` → `ЗАЩ` (89), `target` → `цели`, `This'll Hurt, Y'know` → «Будет больно, знаешь ли», `Thermite Punch!` → «Термитовый удар!», `Buddy Up With Ibuki Today!` → «Сегодня подружись с Ибуки!», `Heater` → «Обогреватель», `Water Cloud` → «Водяное облако», `Emergency Vehicle No. 11` → «Машина экстренной помощи №11», `Aiding Mindset` → «Настрой на помощь», `Sales` → «Продажи», `Shellflower` → «Цветок-ракушка», шаблоны «Please refer…», «(Your Name Here)», «(Recipient's Name)»; исправлен род в 10 репликах про Сэнсэя; 3 423 строки изменено относительно v13.4;
  - v13.4 — имена и названия: `Ремедиальные Рыцари` вместо «Ремедиал Найтс» (все падежи), `Железнодорожная академия Хайлендер` вместо «Хайлендер Рейлроуд» / «Хайлендерская железная дорога» / «Академия Железной Дороги Хайлендера», `Антикварный Серафим` вместо «Antique Seraphim» / «Антик Серафим» / «Антикварная Серафима», `Отряд Фореклоз` вместо «Отряд по принудительному взысканию»; 129 строк изменено относительно v13.3;
  - v13.3 — чистка legacy-терминов: «Отряд Фореклоз» (вместо «группа/спецназ/спецподразделение/оперативная группа по выселению»), «Команда старост Геенны» (вместо «Отряд префектуры Геенна»), «Тринити» (вместо «Тринити Генерал»/«Общая школа»/«Общее училище»), склонение «Геенны» в сочетаниях (район, Лига наследия, Кубок, вечеринка, Кампус, Площадь, участник), «Майн» вместо «Мине» (Mine), «Клуб сладостей после школы»; 229 строк изменено относительно v13.2;
  - v13.2 — сплошная унификация по всему корпусу: написания имён (`Хошино`, `Сэрика`, `Азуза`, `Хьяккияко`, `Хяккарёран`, `Тинацу`, `Отохана`, `Кадзуса`), склонение `Академия Геенны`, `район/школа/пустыня Абидоса`, `Ариуса`, `базилика Ариуса`, `Решатель проблем`, `Команда старост`; 1 166 строк изменено относительно v13.1;
  - терминология и канон: `Генеральный ученический совет`, `ученик/ученица` и `ученический совет`, `Отряд правосудия`, `Отряд Фореклоз`, `Команда старост` / `Комитет старост`, `Общество Пандемониума`, `Чайная вечеринка`, `Променад Чёрной Черепахи`, `Шиттимский сундук`, `Природная Красота`, `Морская школа Одиссея`, `Золотое Руно`, `Клуб дополнительных занятий`, `Железнодорожная академия Хайлендер`, `Академия Геенна` / `Геенны`, `Шун (маленькая)`;
  - имена: `Арис` (единое несклоняемое написание, женский род), `Кэй`, `Майн`, `Нацу`, `Бина`, `Отохана Сумирэ`, `Кёямы Кадзусы`, `Аби-Эшу`, `Блю Архив`;
  - грамматика, род и падежи: исправлены согласования в сотнях строк (Арис — «восстановлена», староста — «пропала»/«старшая», Черино — «задумала», «Сэнсэя похищают», «Сэнсэю удастся», «Т-только» без пробелов вокруг дефиса и т.п.);
  - смысл, кальки и структура: убраны подмены текста (UI 2581663900 — восстановлен перевод про Синее и Красное Ядра), исправлены кальки и обороты («По ту сторону добра и зла», «вместо Генерального ученического совета», «Искра, за которой гонялась девочка», «щель масс», «снежный конус» и др.), удалён технический префикс `i3;Карин;02;` в строке 139286.
- **Язык-источник:** только английский (`TextEn` / `En`); структура, теги, плейсхолдеры и переносы строк сохраняются 1:1.
- **Проверки:** `PRAGMA integrity_check = ok`; CRC32 собранной базы совпадает с оригиналом (`0x56979e10`); сборка из чистой базы через `tools/apply_translation.py`: сюжет 225 501/225 501, UI 20 883/20 883, доп. таблицы 109 148/109 148, пропусков — 0. Детерминированные проверки и guard-правила по всему корпусу: 0 срабатываний. v13.1 прошла независимую проверку в Google AI Mode (`VERDICT: PASS`); изменения v13.6 проверены детерминированными воротами и guard-правилами (0 срабатываний).
- **Живой тест в игре** автоматически не проводился.

Подробности: [docs/STATUS_V13_6.md](docs/STATUS_V13_6.md). Машиночитаемые метрики и хэши файлов: [data/manifest.json](data/manifest.json).

## Что внутри

```
data/
  story_ru.jsonl.gz   # сюжет: {"rowid", "gid", "en", "ru"}
  ui_ru.jsonl.gz      # интерфейс: {"key", "en", "ru"}
  extra_ru.jsonl.gz   # доп. таблицы: {"table", "rowid", "slot", "target_pos", "en", "ru"}
  glossary_ru.tsv     # глоссарий имён и терминов (термин<TAB>тип<TAB>перевод)
  manifest.json       # версия, счётчики, размеры и SHA256 файлов данных
tools/
  apply_translation.py # применяет перевод к ExcelDB.db и восстанавливает CRC32
  fb_tool.py           # разбор/подмена строк в FlatBuffer-блобах
  crc_fix.py           # восстановление CRC32 после правки
docs/
  STATUS_V13_6.md            # статус и проверки сборки v13.6
  STATUS_V13_5.md            # статус и проверки сборки v13.5 (история)
  STATUS_V13_4.md            # статус и проверки сборки v13.4 (история)
  STATUS_V13_3.md            # статус и проверки сборки v13.3 (история)
  STATUS_V13_2.md            # статус и проверки сборки v13.2 (история)
  STATUS_V13_1.md            # статус и проверки сборки v13.1 (история)
  STATUS_V13.md              # статус и проверки сборки v13
  TRANSLATION_PIPELINE_RU.md # правила перевода и контроля качества
  BUILD_LOG.md               # краткая история сборок
```

## Как применить

Нужны Python 3.10+ и модуль `sqlcipher3` (SQLCipher; обычно ставится через `pip install sqlcipher3`; если модуль не находит библиотеку — установи SQLCipher в систему). Также нужен ключ SQLCipher от `ExcelDB.db` твоей версии игры — **в репозитории его нет**.

```powershell
python tools/apply_translation.py `
  --db "C:\Program Files (x86)\Steam\steamapps\common\BlueArchive\BlueArchive_Data\StreamingAssets\PUB\Resource\Preload\TableBundles\ExcelDB.db" `
  --key <64-символьный-hex> `
  --out ExcelDB_ru.db
```

По умолчанию скрипт берёт `data/story_ru.jsonl.gz`, `data/ui_ru.jsonl.gz` и `data/extra_ru.jsonl.gz` из репозитория. Ключ можно передать и через переменную окружения `BA_DB_KEY`.

Что делает патчер:
1. Копирует исходный `ExcelDB.db` в `--out` (исходный файл не изменяется).
2. Сюжет правит по `rowid` (поле `TextEn`), интерфейс — по `Key` (поле `En`), доп. таблицы — по `rowid` + позиции строки в FlatBuffer-блобе.
3. Перед каждой заменой сверяет старое значение с `en` из датасета — при несовпадении версии игры строка пропускается, а не портится.
4. Восстанавливает CRC32 исходного файла и проверяет `PRAGMA integrity_check`.
5. Печатает сводку (сколько строк применено/пропущено), CRC, SHA256 и размер результата.

Дополнительные ключи: `--tables Table1,Table2` (подмножество доп. таблиц), `--no-extra` (без доп. таблиц), `--story/--ui/--extra` (свои пути к датасетам).

## Применение в игре

1. Закрой игру.
2. Сделай бэкап оригинального `ExcelDB.db`.
3. Положи полученный `ExcelDB_ru.db` на место `ExcelDB.db`.
4. Запусти игру.

## Обновления игры

Steam при обновлении возвращает оригинальную базу. Перевод привязан к `rowid`/`Key`/позициям строк, поэтому после крупного обновления датасеты нужно пересобрать под новую базу; патчер не портит несовпавшие строки, но новые таблицы/строки останутся на английском до обновления данных.

## Ограничения

- `CharacterDialogEmojiDBSchema` переведена в v13.5 (395 текстовых реплик); служебные ключи эмодзи (`Angry`, `Angry_Nobubble` и т.п.) остаются как в оригинале.
- `LocalizeSkillEffectDBSchema` и `LocalizeSkillNewDBSchema` не включены: там только тестовые/`Dummy`-строки и служебный мусор.
- Имена собственные, хэштеги, коды, обозначения типов оружия (`SR`, `AR`, `SG`, `MG` и т.п.) и часть латинских аббревиатур (`Blu-ray`, `EX`, `HP`, `ATK`, `MomoTalk`) оставлены как в оригинале; имена и термины из глоссария переведены (включая `Eleph` → `Элеф`).
- В репозитории нет `ExcelDB.db`, игровых файлов и ключа SQLCipher.

## Частые вопросы (FAQ)

**Где скачать русский перевод Blue Archive для Steam?**
Готовый архив — в разделе [Releases v13.6](https://github.com/IvoryDD-dev/blue-archive-ru-translation/releases/tag/v13.6) (`blue-archive-ru-v13.6.zip`). Там же `SHA256SUMS.txt` для проверки.

**Как установить русификатор Blue Archive?**
Распакуй архив, установи Python 3.10+ и `sqlcipher3`, закрой игру, сделай бэкап `ExcelDB.db` и запусти `tools/apply_translation.py --db ... --key ... --out ExcelDB_ru.db`. Затем положи `ExcelDB_ru.db` вместо `ExcelDB.db`. Подробная команда — в разделе [«Как применить»](#как-применить).

**Нужен ли ключ SQLCipher?**
Да, ключ от `ExcelDB.db` твоей версии игры. В репозитории его нет — он не распространяется вместе с переводом.

**Это безопасно?**
Да: открытые скрипты без `.exe`, исходная база не изменяется (патчер пишет в `--out`), CRC32 восстанавливается до исходного, перед заменой проверяется `PRAGMA integrity_check`. Всё равно делай бэкап перед установкой.

**Перевод работает после обновления игры?**
Патчер сверит старые строки и не испортит несовпавшие, но новые строки останутся на английском, пока данные не обновят под новую версию базы.

**Почему часть текста осталась на английском?**
Имена собственные, хэштеги, коды, обозначения типов оружия (`SR`, `AR`, `SG` и т.п.) и часть латинских аббревиатур (`Blu-ray`, `EX`, `HP`, `MomoTalk`) не переводятся намеренно; имена и термины из глоссария переведены. Подробнее — в разделе «Ограничения».

## Документация

- [docs/STATUS_V13_6.md](docs/STATUS_V13_6.md) — статус, состав и проверки v13.6.
- [docs/TRANSLATION_PIPELINE_RU.md](docs/TRANSLATION_PIPELINE_RU.md) — правила перевода и пайплайн.
- [docs/BUILD_LOG.md](docs/BUILD_LOG.md) — история сборок.

## English

Russian fan localization (RU) for **Blue Archive** (Steam Global, English build). The source of meaning and structure is English only; tags, placeholders and line breaks are preserved.

- **Release v13.6:** [blue-archive-ru-v13.6.zip](https://github.com/IvoryDD-dev/blue-archive-ru-translation/releases/tag/v13.6) — translation data (`data/`), patcher (`tools/`), docs.
- **Contents:** 225,501 story rows, 20,883 UI keys, 109,148 extra-table items in 15 tables (MomoTalk, lobby dialogues, event descriptions, skills, subtitles, profiles, names, errors, gacha shop, mini-game, emoji-dialog lines).
- **v13.6 focus:** 23,792 rows changed/added over v13 (9,395 over v13.5): quotes → «…» (7,000+ rows), restored ё (ещё, её, пришёл, идёт, счёт…), case fixes for Команда старост / ученический совет / Клуб дополнительных занятий / Транс-пустынная железная дорога, em dashes, ellipses, Я-я stutters; translated skill terms (Abi-Eshuh, Fan Service, Dealer, Furin Kazan, Travel Bag, May I Have Your Attention, HE Shell Autoloader, Battlefield Sensations, Sticky Fluid, Decaying Drum Barrel, Meshulash, Strong Fundamentals…), EX-скилл/EX-навык → EX-умение (144 rows); Mindscape Bloom → «Расцвет Сознания», Knockout Pipe → «Трубка нокаута», Choice Box, STEP UP, Premium Dash. Earlier: v13.5 typography pass (stutter hyphens, trailing spaces, и.о., Чертёж, Сигуре; ATK→АТК, DEF→ЗАЩ, skill terms); Ремедиальные Рыцари, Железнодорожная академия Хайлендер, Антикварный Серафим; legacy terms (Отряд Фореклоз, Команда старост Геенны, Тринити, Майн); canon spellings (Хошино, Сэрика, Азуза, Хьяккияко, Хяккарёран, Тинацу, Отохана, Кадзуса). v13.1 passed an independent audit in Google AI Mode (`VERDICT: PASS`); v13.2–v13.6 changes passed deterministic guards (0 hits).
- **Usage:** install Python 3.10+ and `sqlcipher3`, then run
  `python tools/apply_translation.py --db "path/to/ExcelDB.db" --key <SQLCipher key hex> --out ExcelDB_ru.db`
  and replace the game's `ExcelDB.db` with the output (backup the original first, close the game).
- **Checks:** output keeps the original CRC32 and passes `PRAGMA integrity_check`. No game DB, game files or SQLCipher key are included.
- **Looking for a Blue Archive Russian translation / RU localization patch for Steam Global?** This repository contains the full v13.6 translation data and patcher (story, UI, MomoTalk, skills, subtitles and more).

## Благодарности

Сообществу моддинга Blue Archive: проектам BA-AX, BA-Term-Replacer, MSBATranslator и другим, чьи публичные материалы помогли разобраться с форматом ExcelDB и проверкой CRC.

## Дисклеймер

Проект не аффилирован с NEXON, NEXON Games, Yostar и Valve. Игра и её файлы принадлежат правообладателям; репозиторий содержит только тексты перевода и инструменты для их применения. Используй на свой страх и риск.
