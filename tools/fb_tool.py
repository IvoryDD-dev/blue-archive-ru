"""Generic FlatBuffers string extractor/patcher for Blue Archive ExcelDB.db."""
import struct


def u32(b, p):
    return struct.unpack_from("<I", b, p)[0]


def find_string_refs(blob):
    """Return {target_pos: [field_pos, ...]} for uoffset-referenced FlatBuffer strings."""
    n = len(blob)
    refs = {}
    for p in range(0, n - 4):
        v = u32(blob, p)
        if v < 4:
            continue
        t = p + v
        if t < 4 or t + 8 > n:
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
        if not s.isprintable():
            continue
        refs.setdefault(t, []).append(p)
    return refs


def extract_strings(blob):
    """Return list of (target_pos, text)."""
    refs = find_string_refs(blob)
    out = []
    for t in sorted(refs):
        L = u32(blob, t)
        out.append((t, blob[t + 4:t + 4 + L].decode("utf-8")))
    return out


def replace_string(blob, target, new_text):
    """Append new_text as a new FlatBuffer string and repoint every uoffset to target."""
    data = new_text.encode("utf-8")
    n = len(blob)
    pad = (-n) % 4
    new_blob = bytearray(blob) + b"\x00" * pad
    new_t = len(new_blob)
    new_blob += struct.pack("<I", len(data)) + data + b"\x00"
    patched = 0
    for p in range(0, n - 4):
        v = u32(blob, p)
        if v and p + v == target:
            struct.pack_into("<I", new_blob, p, new_t - p)
            patched += 1
    if patched == 0:
        return bytes(blob)
    return bytes(new_blob)
