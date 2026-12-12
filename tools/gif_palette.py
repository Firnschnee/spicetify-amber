"""Read or rewrite every colour table in a GIF without re-encoding frames."""
import sys

def tables(data):
    """Yield (offset, count) for the global and every local colour table."""
    pos = 13
    flags = data[10]
    if flags & 0x80:
        n = 2 << (flags & 7)
        yield pos, n
        pos += 3 * n
    while pos < len(data):
        b = data[pos]
        if b == 0x21:  # extension
            pos += 2
            while data[pos]:
                pos += data[pos] + 1
            pos += 1
        elif b == 0x2C:  # image descriptor
            f = data[pos + 9]
            pos += 10
            if f & 0x80:
                n = 2 << (f & 7)
                yield pos, n
                pos += 3 * n
            pos += 1  # LZW min code size
            while data[pos]:
                pos += data[pos] + 1
            pos += 1
        elif b == 0x3B:
            return
        else:
            raise ValueError(f"unexpected block 0x{b:02x} at {pos}")

if __name__ == "__main__":
    data = bytearray(open(sys.argv[1], "rb").read())
    seen = set()
    for off, n in tables(data):
        for i in range(n):
            seen.add(tuple(data[off + 3 * i: off + 3 * i + 3]))
    print(len(list(tables(data))), "tables")
    print(sorted(seen))
