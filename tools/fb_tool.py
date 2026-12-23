"""FlatBuffers helpers for Blue Archive ExcelDB.db.

All patching is append-only: new strings are appended at the end of the row blob,
and only the corresponding uoffset reference(s) are updated. Existing bytes never
move, so unrelated fields/languages stay intact.
"""
import struct


def u32(b, p):
    return struct.unpack_from("<I", b, p)[0]


def _is_printable_text(s):
    return all(c.isprintable() or c in "\n\r\t" for c in s)


def find_string_refs(blob):
    """Return {target_pos: [ref_pos, ...]} for uoffset-referenced FlatBuffer strings.

    Only strings referenced by a uoffset from somewhere in the blob are returned.
    """
    n = len(blob)
    refs = {}
    for p in range(0, n - 4):
        v = u32(blob, p)
        if v < 4:
            continue
        t = p + v
        if t < 4 or t + 4 > n:
            continue
        L = u32(blob, t)
        if L == 0 or t + 4 + L >= n:
            continue
        if blob[t + 4 + L] != 0:
            continue
        raw = blob[t + 4:t + 4 + L]
        if b"\x00" in raw:
            continue
        try:
            s = raw.decode("utf-8")
        except UnicodeDecodeError:
            continue
        if not _is_printable_text(s):
            continue
        refs.setdefault(t, []).append(p)
    return refs


def extract_strings(blob):
    """Return list of (target_pos, text) sorted by target_pos."""
    refs = find_string_refs(blob)
    out = []
    for t in sorted(refs):
        L = u32(blob, t)
        out.append((t, blob[t + 4:t + 4 + L].decode("utf-8")))
    return out


def patch_strings(blob, replacements):
    """Append new strings and repoint validated uoffset references.

    replacements: iterable of (target_pos, new_text).
    Returns (new_blob, applied, skipped_targets).
    """
    refs = find_string_refs(blob)
    n = len(blob)
    pad = (-n) % 4
    out = bytearray(blob) + b"\x00" * pad
    applied = 0
    skipped = []
    for pos, new_text in replacements:
        ps = refs.get(pos)
        if not ps:
            skipped.append(pos)
            continue
        data = new_text.encode("utf-8")
        new_t = len(out)
        out += struct.pack("<I", len(data)) + data + b"\x00"
        for p in ps:
            struct.pack_into("<I", out, p, new_t - p)
        applied += 1
    return bytes(out), applied, skipped


def replace_string(blob, target, new_text):
    """Compatibility wrapper: replace one referenced string by target_pos."""
    nb, applied, _ = patch_strings(blob, [(target, new_text)])
    return nb if applied else bytes(blob)


def field_info(blob, field_idx):
    """Return (uoffset_pos, string_pos, old_text) for a String field or None."""
    if len(blob) < 8:
        return None
    table_pos = u32(blob, 0)
    if table_pos + 4 > len(blob):
        return None
    soffset = struct.unpack_from("<i", blob, table_pos)[0]
    vtable_pos = table_pos - soffset
    if vtable_pos < 0 or vtable_pos + 4 + 2 * field_idx + 2 > len(blob):
        return None
    voff = struct.unpack_from("<H", blob, vtable_pos + 4 + 2 * field_idx)[0]
    if voff == 0:
        return None
    pos = table_pos + voff
    if pos + 4 > len(blob):
        return None
    sp = pos + u32(blob, pos)
    if sp + 4 > len(blob):
        return None
    L = u32(blob, sp)
    if sp + 4 + L > len(blob):
        return None
    return pos, sp, blob[sp + 4:sp + 4 + L].decode("utf-8", "replace")


def field_string(blob, field_idx):
    info = field_info(blob, field_idx)
    return info[2] if info else None


def set_field_string(blob, field_idx, new_text, expect=None):
    """Patch one String field in a FlatBuffer table (no whole-blob rescan).

    Returns (new_blob, ok, old_or_reason).
    """
    info = field_info(blob, field_idx)
    if not info:
        return bytes(blob), False, "field_missing"
    pos, sp, old = info
    if expect is not None and old != expect:
        return bytes(blob), False, "old_mismatch:" + old[:60]
    data = new_text.encode("utf-8")
    n = len(blob)
    pad = (-n) % 4
    out = bytearray(blob) + b"\x00" * pad
    new_t = len(out)
    out += struct.pack("<I", len(data)) + data + b"\x00"
    struct.pack_into("<I", out, pos, new_t - pos)
    return bytes(out), True, old
