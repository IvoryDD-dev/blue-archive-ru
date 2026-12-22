"""Apply the Russian translation (UI + story) to a Blue Archive ExcelDB.db.

The game DB is SQLCipher-encrypted; pass its key with --key or BA_DB_KEY.
The output keeps the original CRC32, so the game's integrity check passes.
"""
import argparse, gzip, json, os, shutil, sqlcipher3, sys, zlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fb_tool import extract_strings, replace_string
from crc_fix import crc_patch_suffix


def load_tsv(path):
    d = {}
    for line in open(path, encoding="utf-8"):
        line = line.rstrip("\n")
        if "\t" in line:
            a, b = line.split("\t", 1)
            d[a] = b
    return d


def load_story(path):
    d = {}
    with gzip.open(path, "rt", encoding="utf-8") as fh:
        for line in fh:
            rec = json.loads(line)
            d[rec["en"]] = rec["ru"]
    return d


def patch_table(con, table, mapping):
    changed = 0
    rows = con.execute(f'SELECT rowid, Bytes FROM "{table}"').fetchall()
    for rowid, blob in rows:
        if not isinstance(blob, (bytes, bytearray)):
            continue
        blob = bytes(blob)
        before = len(blob)
        for target, s in extract_strings(blob):
            if s in mapping:
                blob = replace_string(blob, target, mapping[s])
        if len(blob) != before:
            con.execute(f'UPDATE "{table}" SET Bytes=? WHERE rowid=?', (blob, rowid))
            changed += 1
    return changed


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--db", required=True, help="clean ExcelDB.db")
    ap.add_argument("--key", default=os.environ.get("BA_DB_KEY"), help="SQLCipher key (hex) or BA_DB_KEY")
    ap.add_argument("--ui", help="ui_ru.tsv")
    ap.add_argument("--story", help="story_ru.jsonl.gz")
    ap.add_argument("--out", required=True)
    args = ap.parse_args()
    if not args.key:
        sys.exit("no key: pass --key or set BA_DB_KEY")

    target = zlib.crc32(open(args.db, "rb").read()) & 0xFFFFFFFF
    shutil.copy2(args.db, args.out)

    con = sqlcipher3.connect(args.out)
    con.execute(f"PRAGMA key = \"x'{args.key}'\"")
    con.execute("PRAGMA journal_mode=DELETE")
    if args.ui:
        n = patch_table(con, "LocalizeDBSchema", load_tsv(args.ui))
        print("UI rows patched:", n)
    if args.story:
        n = patch_table(con, "ScenarioScriptDBSchema", load_story(args.story))
        print("story rows patched:", n)
    con.commit()
    con.execute("PRAGMA wal_checkpoint(TRUNCATE)")
    con.close()

    data = open(args.out, "rb").read()
    if zlib.crc32(data) & 0xFFFFFFFF != target:
        with open(args.out, "ab") as fh:
            fh.write(crc_patch_suffix(data, target))
    final = zlib.crc32(open(args.out, "rb").read()) & 0xFFFFFFFF
    print("crc:", hex(final), "target:", hex(target), "match:", final == target)

    con = sqlcipher3.connect(args.out)
    con.execute(f"PRAGMA key = \"x'{args.key}'\"")
    print("integrity:", con.execute("PRAGMA integrity_check").fetchone()[0])
    con.close()


if __name__ == "__main__":
    main()
