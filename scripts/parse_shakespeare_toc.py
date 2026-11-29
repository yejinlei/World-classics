import struct
import re
import json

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

# Decompress first 35 records to get the full TOC
toc_texts = []
for r in range(1, 35):
    with open(mobi_path, 'rb') as f:
        f.seek(record_offsets[r])
        comp = f.read(record_offsets[r+1] - record_offsets[r])
    ts = get_trailing_size(comp, flags)
    decomp = decompress_palmdoc(comp[:len(comp) - ts])
    toc_texts.append(decomp.decode('utf-8', errors='ignore'))

joined_toc = "".join(toc_texts)

toc_matches = re.findall(r'<a\s+filepos=(\d+)><font[^>]*>(.*?)</font></a>', joined_toc)
print(f"Total TOC matches found: {len(toc_matches)}")

plays = []
for fp_str, title in toc_matches:
    fp = int(fp_str)
    clean_title = re.sub(r'（莎士比亚全集.*', '', title).strip()
    if clean_title and clean_title != '总目录' and not any(p['title'] == clean_title for p in plays):
        plays.append({'title': clean_title, 'filepos': fp, 'raw_title': title})

print(f"Parsed {len(plays)} Shakespeare plays/works:")
for i, p in enumerate(plays, 1):
    print(f"  {i:02d}. 《{p['title']}》 -> filepos: {p['filepos']}")

with open('data/shakespeare_toc.json', 'w', encoding='utf-8') as f:
    json.dump(plays, f, ensure_ascii=False, indent=2)
