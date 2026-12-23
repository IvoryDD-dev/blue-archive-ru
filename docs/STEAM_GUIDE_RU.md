# Русификатор Blue Archive — полный русский перевод v12 (Steam Global)

Полный русский перевод **Blue Archive** для Steam Global: сюжет, интерфейс, MomoTalk, навыки, описания событий, субтитры, профили и все текстовые таблицы. Открытые данные и патчер, без `.exe`.

- Репозиторий: https://github.com/IvoryDD-dev/blue-archive-ru-translation
- Релиз v12: https://github.com/IvoryDD-dev/blue-archive-ru-translation/releases/tag/v12
- Сайт: https://ivorydd-dev.github.io/blue-archive-ru-translation/
- Состав v12: **225 501** строка сюжета, **20 876** ключей интерфейса, **108 600** строк в 14 дополнительных таблицах (MomoTalk, диалоги в лобби, события, навыки, субтитры, профили, имена, ошибки, гача-баннеры, мини-игра).

## Что переведено

- **Сюжет (`ScenarioScriptDBSchema`)** — 225 501 строка, включая свежий хвост и 221 исправление старых ошибок.
- **Интерфейс (`LocalizeDBSchema`)** — 20 876 ключей, включая 945 ранее пропущенных строк и UI-хотфиксы (форматы дат/времени, «Отряд», «Клуб»).
- **Дополнительные таблицы (14 таблиц)** — 108 600 строк: MomoTalk (`AcademyMessanger`, `CharacterDialog`), диалоги в лобби, описания событий, навыки, субтитры, профили, имена, ошибки, гача-баннеры, мини-игра.
- **Глоссарий** — единые имена и термины (`Геенна`, `Тринити`, `Миллениум`, `Хайлендер`, `Хьяккияко`, `Шанхайджин`, `Сэнсэй`, `Шале` и др.).
- Язык-источник — **только английский** (`TextEn` / `En`). Теги, плейсхолдеры и переносы строк сохранены 1:1.

## Скачать

1. Открой [релиз v12](https://github.com/IvoryDD-dev/blue-archive-ru-translation/releases/tag/v12).
2. Скачай **`blue-archive-ru-v12.zip`** (данные перевода, патчер, документация) и **`SHA256SUMS.txt`**.
3. Распакуй архив в удобную папку (не в системные каталоги).

## Как установить

Нужны:
- Windows, установленная **Blue Archive** из Steam (английская версия);
- Python 3.10+;
- модуль `sqlcipher3` (`pip install sqlcipher3`; если модуль не находит библиотеку — установи SQLCipher в систему);
- 64-символьный ключ SQLCipher от `ExcelDB.db` твоей версии игры. В репозитории он не публикуется.

Шаги:
1. Полностью закрой игру.
2. Сделай бэкап оригинального `ExcelDB.db`:
   `C:\Program Files (x86)\Steam\steamapps\common\BlueArchive\BlueArchive_Data\StreamingAssets\PUB\Resource\Preload\TableBundles\ExcelDB.db`
3. В распакованной папке архива открой PowerShell и выполни:

```powershell
python tools/apply_translation.py `
  --db "C:\Program Files (x86)\Steam\steamapps\common\BlueArchive\BlueArchive_Data\StreamingAssets\PUB\Resource\Preload\TableBundles\ExcelDB.db" `
  --key <64-символьный-ключ> `
  --out ExcelDB_ru.db
```

4. Патчер сверит старые строки с датасетом, применит перевод, восстановит CRC32 исходного файла и проверит `PRAGMA integrity_check`. В конце он напечатает сводку и SHA256.
5. Замени `ExcelDB.db` в папке игры на полученный `ExcelDB_ru.db` (оригинал останется в бэкапе).
6. Запусти игру.

Ключ можно передать и через переменную окружения `BA_DB_KEY`. Дополнительные параметры: `--tables Table1,Table2` (подмножество таблиц), `--no-extra`, `--story/--ui/--extra` (свои файлы данных).

## Проверки

- CRC32 собранной базы совпадает с оригиналом (`0x56979e10`); `PRAGMA integrity_check = ok`.
- Сборка из чистой базы через `tools/apply_translation.py` применяет все 225 501 строку сюжета, 20 876 ключей UI и 108 600 строк доп. таблиц; пропусков — 0; расхождений с эталоном — 0.
- В архиве только открытые скрипты и данные, без `.exe`, игровых файлов и ключа.
- Перед установкой всегда делай бэкап. Использование модификации — на твой страх и риск; не используй в коммерческих целях.

## Частые вопросы

**Игра обновилась, перевод слетел?**
Steam возвращает оригинальный `ExcelDB.db`. После обновления нужны обновлённые данные под новую версию игры; патчер не портит несовпавшие строки, но новые строки останутся на английском до обновления датасета.

**Почему некоторые слова остались на английском?**
Имена собственные, хэштеги, коды, часть латинских терминов (`Blu-ray`, `Eleph`) и внутренние ключи эмодзи (`CharacterDialogEmojiDBSchema`) не переводятся намеренно.

**Это безопасно?**
Скрипты открытые, исходный файл не изменяется (патчер пишет в `--out`), CRC32 восстанавливается до исходного, проверяется целостность SQLite. Всё равно делай бэкап.

**Где сообщить об ошибке?**
Issues на GitHub: https://github.com/IvoryDD-dev/blue-archive-ru-translation/issues

## Changelog v12

- Сюжет: +1 656 свежих строк, +221 исправление, потерь кириллицы — 0.
- Интерфейс: +945 пропущенных ключей, 18 UI-хотфиксов, исправлена формулировка ключа `2791927741`.
- Доп. таблицы: переведено 14 таблиц (108 600 строк), терминология приведена к канону (`Геенна`, `Арк Рейнджерс`, `Тринити`, `Миллиниум` и др.).
- Русификатор не запускает игру и не содержит античит-обходов.

## English

Russian fan localization (RU) for **Blue Archive** (Steam Global, English build): 225,501 story rows, 20,876 UI keys and 108,600 items across 14 extra tables, plus an open-source Python patcher for `ExcelDB.db`. Download the v12 release, run `tools/apply_translation.py` with your clean `ExcelDB.db` and SQLCipher key, and replace the game database while the game is closed. No game files or SQLCipher key are included. Not affiliated with NEXON, NEXON Games or Yostar.
