"""Apply the Blue Archive RU translation to a clean ExcelDB.db (Steam Global, English build).

The game DB is SQLCipher-encrypted; pass its key with --key or BA_DB_KEY.
The output keeps the original CRC32 (game integrity check) and is verified with
PRAGMA integrity_check.

Datasets (defaults are in ../data relative to this script):
  --story  story_ru.jsonl.gz  {"rowid","gid","en","ru"}              ScenarioScriptDBSchema.TextEn
  --ui     ui_ru.jsonl.gz     {"key","en","ru"}                      LocalizeDBSchema.En
  --extra  extra_ru.jsonl.gz  {"table","rowid","slot","target_pos",
                               "en","ru"}                           extra localization tables

Every patch validates the old value against the dataset `en` first, so applying
to a mismatched/newer game DB cannot silently corrupt rows.
"""
import argparse
import collections
import gzip
import hashlib
import json
import os
import shutil
import sys
import zlib

import sqlcipher3

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from fb_tool import extract_strings, patch_strings, set_field_string
from crc_fix import crc_patch_suffix

SCENARIO_TEXT_EN_FIELD = 12
LOCALIZE_EN_FIELD = 5
CHUNK = 500


def load_jsonl_gz(path):
    with gzip.open(path, "rt", encoding="utf-8") as fh:
        for line in fh:
            if line.strip():
                yield json.loads(line)


def fetch_rows(con, table, rowids):
    rowids = list(rowids)
    out = {}
    for i in range(0, len(rowids), CHUNK):
        part = rowids[i:i + CHUNK]
        q = f'SELECT rowid, Bytes FROM "{table}" WHERE rowid IN ({",".join("?" * len(part))})'
        for rid, blob in con.execute(q, part):
            if blob is not None:
                out[rid] = bytes(blob)
    return out


def apply_story(con, path):
    recs = list(load_jsonl_gz(path))
    by_id = {r["rowid"]: r for r in recs}
    rows = fetch_rows(con, "ScenarioScriptDBSchema", by_id.keys())
    updates = []
    skipped = collections.Counter()
    for rid, r in by_id.items():
        blob = rows.get(rid)
        if blob is None:
            skipped["missing_row"] += 1
            continue
        nb, ok, info = set_field_string(blob, SCENARIO_TEXT_EN_FIELD, r["ru"], expect=r["en"])
        if not ok:
            skipped["already_or_mismatch" if str(info).startswith("old_mismatch") else str(info)] += 1
            continue
        updates.append((nb, rid))
    for i in range(0, len(updates), CHUNK):
        con.executemany('UPDATE "ScenarioScriptDBSchema" SET Bytes=? WHERE rowid=?', updates[i:i + CHUNK])
    return len(updates), len(by_id), dict(skipped)


def apply_ui(con, path):
    recs = list(load_jsonl_gz(path))
    by_key = {r["key"]: r for r in recs}
    rows_by_key = collections.defaultdict(list)
    for rid, key, blob in con.execute('SELECT rowid, Key, Bytes FROM "LocalizeDBSchema"'):
        if blob is not None:
            rows_by_key[key].append((rid, bytes(blob)))
    updates = []
    skipped = collections.Counter()
    for key, r in by_key.items():
        cand = rows_by_key.get(key)
        if not cand:
            skipped["missing_row"] += 1
            continue
        done = False
        for rid, blob in cand:
            nb, ok, info = set_field_string(blob, LOCALIZE_EN_FIELD, r["ru"], expect=r["en"])
            if ok:
                updates.append((nb, rid))
                done = True
            elif str(info).startswith("old_mismatch"):
                skipped["already_or_mismatch"] += 1
            else:
                skipped[str(info)] += 1
        if not done and not cand:
            skipped["missing_row"] += 1
    con.executemany('UPDATE "LocalizeDBSchema" SET Bytes=? WHERE rowid=?', updates)
    return len(updates), len(by_key), dict(skipped)


def apply_extra(con, path, only_tables=None):
    recs = list(load_jsonl_gz(path))
    by_table = collections.defaultdict(lambda: collections.defaultdict(list))
    for r in recs:
        if only_tables and r["table"] not in only_tables:
            continue
        by_table[r["table"]][r["rowid"]].append(r)
    tables = {row[0] for row in con.execute("SELECT name FROM sqlite_master WHERE type='table'")}
    total_patched = 0
    total_recs = 0
    skipped = collections.Counter()
    per_table = {}
    for table, rows_map in by_table.items():
        if table not in tables:
            skipped["missing_table:" + table] += 1
            continue
        rows = fetch_rows(con, table, rows_map.keys())
        updates = []
        patched = 0
        rec_count = sum(len(v) for v in rows_map.values())
        total_recs += rec_count
        for rid, items in rows_map.items():
            blob = rows.get(rid)
            if blob is None:
                skipped["missing_row"] += len(items)
                continue
            pos2str = dict(extract_strings(blob))
            repls = []
            for it in items:
                if pos2str.get(it["target_pos"]) != it["en"]:
                    skipped["already_or_mismatch"] += 1
                    continue
                repls.append((it["target_pos"], it["ru"]))
            if not repls:
                continue
            nb, applied, bad = patch_strings(blob, repls)
            skipped["no_refs"] += len(bad)
            if applied:
                updates.append((nb, rid))
                patched += applied
        for i in range(0, len(updates), CHUNK):
            con.executemany(f'UPDATE "{table}" SET Bytes=? WHERE rowid=?', updates[i:i + CHUNK])
        per_table[table] = patched
        total_patched += patched
    return total_patched, total_recs, per_table, dict(skipped)


def main():
    data_dir = os.path.join(os.path.dirname(HERE), "data")
    ap = argparse.ArgumentParser(description="Apply Blue Archive RU translation to ExcelDB.db")
    ap.add_argument("--db", required=True, help="clean ExcelDB.db")
    ap.add_argument("--key", default=os.environ.get("BA_DB_KEY"), help="SQLCipher key (64 hex chars) or BA_DB_KEY")
    ap.add_argument("--story", default=os.path.join(data_dir, "story_ru.jsonl.gz"))
    ap.add_argument("--ui", default=os.path.join(data_dir, "ui_ru.jsonl.gz"))
    ap.add_argument("--extra", default=os.path.join(data_dir, "extra_ru.jsonl.gz"))
    ap.add_argument("--out", required=True, help="output DB path (must differ from --db)")
    ap.add_argument("--tables", default="", help="comma-separated subset of extra tables (default: all)")
    ap.add_argument("--no-extra", action="store_true", help="skip extra tables")
    args = ap.parse_args()
    if not args.key:
        sys.exit("no key: pass --key or set BA_DB_KEY")
    if os.path.abspath(args.db) == os.path.abspath(args.out):
        sys.exit("--out must differ from --db (keep the clean DB intact; make a backup before replacing it in game)")

    src_size = os.path.getsize(args.db)
    target_crc = zlib.crc32(open(args.db, "rb").read()) & 0xFFFFFFFF
    print(f"source: {args.db} ({src_size} bytes), CRC32 {target_crc:#010x}", flush=True)
    shutil.copy2(args.db, args.out)

    con = sqlcipher3.connect(args.out)
    con.execute(f"PRAGMA key = \"x'{args.key}'\"")
    con.execute("PRAGMA journal_mode=DELETE")
    con.execute("BEGIN")
    summary = {}
    if args.story and os.path.exists(args.story):
        patched, total, skipped = apply_story(con, args.story)
        summary["story"] = {"patched": patched, "total": total, "skipped": skipped}
        print("story:", summary["story"], flush=True)
    if args.ui and os.path.exists(args.ui):
        patched, total, skipped = apply_ui(con, args.ui)
        summary["ui"] = {"patched": patched, "total": total, "skipped": skipped}
        print("ui:", summary["ui"], flush=True)
    if not args.no_extra and args.extra and os.path.exists(args.extra):
        only = [x.strip() for x in args.tables.split(",") if x.strip()] or None
        patched, total, per_table, skipped = apply_extra(con, args.extra, only)
        summary["extra"] = {"patched": patched, "total": total, "tables": per_table, "skipped": skipped}
        print("extra:", summary["extra"], flush=True)
    con.commit()
    con.execute("PRAGMA wal_checkpoint(TRUNCATE)")
    con.close()

    data = open(args.out, "rb").read()
    if zlib.crc32(data) & 0xFFFFFFFF != target_crc:
        with open(args.out, "ab") as fh:
            fh.write(crc_patch_suffix(data, target_crc))
    final_crc = zlib.crc32(open(args.out, "rb").read()) & 0xFFFFFFFF
    print(f"crc: {final_crc:#010x}, target: {target_crc:#010x}, match: {final_crc == target_crc}", flush=True)

    con = sqlcipher3.connect(f"file:{args.out}?mode=ro", uri=True)
    con.execute(f"PRAGMA key = \"x'{args.key}'\"")
    integrity = con.execute("PRAGMA integrity_check").fetchone()[0]
    con.close()
    h = hashlib.sha256()
    with open(args.out, "rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    print(f"integrity: {integrity}", flush=True)
    print(f"output: {args.out} ({os.path.getsize(args.out)} bytes), sha256: {h.hexdigest()}", flush=True)
    if final_crc != target_crc:
        sys.exit("CRC restore failed")
    if integrity != "ok":
        sys.exit("integrity_check failed")


if __name__ == "__main__":
    main()
