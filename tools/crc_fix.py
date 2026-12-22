"""Append 4 bytes to data so its CRC32 equals target (GF(2) solve)."""
import zlib


def _crc(data):
    return zlib.crc32(data) & 0xFFFFFFFF


def crc_patch_suffix(data: bytes, target: int) -> bytes:
    """Return 4-byte suffix s with crc32(data + s) == target."""
    # Affinity requires the reference point to be a 4-byte suffix too.
    base = _crc(data + b"\x00\x00\x00\x00")
    # basis vectors: delta of crc when flipping each bit of the 4-byte suffix
    deltas = []
    for bit in range(32):
        suffix = bytearray(4)
        suffix[bit // 8] = 1 << (bit % 8)
        deltas.append(_crc(data + bytes(suffix)) ^ base)
    need = target ^ base

    # Gaussian elimination over GF(2): solve sum(x_i * deltas[i]) = need
    rows = [(deltas[i], 1 << i) for i in range(32)]
    pivots = {}
    for vec, mask in rows:
        v, m = vec, mask
        while v:
            hb = v.bit_length() - 1
            if hb in pivots:
                pv, pm = pivots[hb]
                v ^= pv
                m ^= pm
            else:
                pivots[hb] = (v, m)
                break
    # reduce need
    v, m = need, 0
    while v:
        hb = v.bit_length() - 1
        if hb not in pivots:
            raise ValueError("no solution")
        pv, pm = pivots[hb]
        v ^= pv
        m ^= pm
    suffix = bytearray(4)
    for i in range(32):
        if (m >> i) & 1:
            suffix[i // 8] ^= 1 << (i % 8)
    assert _crc(data + bytes(suffix)) == target, "crc patch failed"
    return bytes(suffix)
