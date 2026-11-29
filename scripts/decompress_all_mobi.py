import struct
import time
import os

def decompress_palmdoc(data):
    out = bytearray()
    i = 0
    n = len(data)
    while i < n:
        b = data[i]
        i += 1
        if b == 0:
            out.append(0)
        elif 1 <= b <= 8:
            out.extend(data[i:i+b])
            i += b
        elif b <= 0x7f:
            out.append(b)
        elif b >= 0xc0:
            out.append(0x20)
            out.append(b ^ 0x80)
        else:
            if i >= n: break
            b2 = data[i]
            i += 1
            distance = ((b & 0x3f) << 5) | (b2 >> 3)
            length = (b2 & 0x07) + 3
            start = len(out) - distance
            for j in range(length):
                out.append(out[start + j])
    return bytes(out)

def get_trailing_size(data, flags):
    size = 0
    for i in range(15, 0, -1):
        if flags & (1 << i):
            v = 0
            shift = 0
            while True:
                pos = len(data) - 1 - size
                if pos < 0: break
                b = data[pos]
                v |= (b & 0x7f) << shift
                size += 1
                if b & 0x80: break
                shift += 7
            size += (v - 1)
    if flags & 1:
        pos = len(data) - 1 - size
        if pos >= 0:
            size += (data[pos] & 3) + 1
    return size

mobi_path = 'books/莎士比亚全集（套装39本 英汉双语).mobi'

t0 = time.time()
with open(mobi_path, 'rb') as f:
    header = f.read(78)
    num_records = struct.unpack('>H', header[76:78])[0]
    record_offsets = []
    for _ in range(num_records):
        data = f.read(8)
        record_offsets.append(struct.unpack('>I', data[0:4])[0])

    f.seek(record_offsets[0])
    rec0 = f.read(record_offsets[1] - record_offsets[0])
    flags = struct.unpack('>H', rec0[242:244])[0]
    text_records_count = struct.unpack('>H', rec0[8:10])[0]

print(f"Total text records to decompress: {text_records_count}")

# Decompress all text records and dump to a temp file
out_cache_path = 'data/shakespeare_full_text.raw'
with open(out_cache_path, 'wb') as out_f, open(mobi_path, 'rb') as mobi_f:
    for r in range(1, text_records_count + 1):
        mobi_f.seek(record_offsets[r])
        comp = mobi_f.read(record_offsets[r+1] - record_offsets[r])
        ts = get_trailing_size(comp, flags)
        decomp = decompress_palmdoc(comp[:len(comp) - ts])
        out_f.write(decomp)
        if r % 2000 == 0 or r == text_records_count:
            print(f"  Decompressed {r}/{text_records_count} records ({r/text_records_count*100:.1f}%) in {time.time()-t0:.1f}s")

sz_mb = os.path.getsize(out_cache_path) / 1024 / 1024
print(f"DONE! Decompressed full MOBI text to {out_cache_path} ({sz_mb:.2f} MB) in {time.time()-t0:.2f}s")
