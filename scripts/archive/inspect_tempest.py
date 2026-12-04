import struct
import re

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

decompressed_chunks = []
cur_pos = 0

print("Mapping record offsets to text positions...")
for r in range(1, 350):
    with open(mobi_path, 'rb') as f:
        f.seek(record_offsets[r])
        comp = f.read(record_offsets[r+1] - record_offsets[r])
    ts = get_trailing_size(comp, flags)
    decomp = decompress_palmdoc(comp[:len(comp) - ts])
    decompressed_chunks.append(decomp)
    cur_pos += len(decomp)
    if cur_pos > 1250000:
        break

full_text = b"".join(decompressed_chunks).decode('utf-8', errors='ignore')
print(f"Decompressed text length for Tempest: {len(full_text)} chars")

tempest_html = full_text[10644:1199925]
print(f"Tempest subslice length: {len(tempest_html)} chars")

headers = re.findall(r'<p[^>]*><font[^>]*size="[567]"[^>]*><b>(.*?)</b></font></p>', tempest_html)
print(f"Headers found in Tempest ({len(headers)}):")
for h in headers[:25]:
    print("  Header:", h)

# Search Act and Scene
acts = re.findall(r'第[一二三四五]幕|ACT\s+[I|V|X]+', tempest_html)
print(f"Acts found: {set(acts)}")
