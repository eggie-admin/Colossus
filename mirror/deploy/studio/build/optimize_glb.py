#!/usr/bin/env python3
"""Optimize lum-v2.glb for web delivery WITHOUT touching geometry positions/normals/uvs:
1) Textures: downscale to <=1024px, PNG->JPEG q85 when the image has no meaningful alpha.
2) Skin attributes: WEIGHTS_0 float32 -> ubyte normalized; JOINTS_0 ushort -> ubyte (94 joints < 256).
Everything else is copied byte-for-byte. Accessor min/max recomputed where data changes.
"""
import struct, json, io, sys
from PIL import Image

SRC, DST = sys.argv[1], sys.argv[2]

data = open(SRC, 'rb').read()
magic, ver, total = struct.unpack_from('<III', data, 0)
assert magic == 0x46546C67
clen, ctype = struct.unpack_from('<II', data, 12)
gltf = json.loads(data[20:20+clen])
bin_off = 20 + clen
blen, btype = struct.unpack_from('<II', data, bin_off)
bin_chunk = bytearray(data[bin_off+8: bin_off+8+blen])

bvs = gltf['bufferViews']
accs = gltf['accessors']

def bv_bytes(bv):
    o = bv.get('byteOffset', 0)
    return bytes(bin_chunk[o:o+bv['byteLength']])

new_chunks = []   # (bytes) appended in order; we rebuild the BIN chunk from scratch
def add_chunk(b, alignment=4):
    while new_chunks_total[0] % alignment:
        new_chunks.append(b'\0'); new_chunks_total[0] += 1
    off = new_chunks_total[0]
    new_chunks.append(b); new_chunks_total[0] += len(b)
    return off
new_chunks_total = [0]
new_bvs = []

def copy_bv(idx):
    bv = dict(bvs[idx])
    raw = bv_bytes(bv)
    off = add_chunk(raw, 4)
    bv['buffer'] = 0; bv['byteOffset'] = off; bv['byteLength'] = len(raw)
    new_bvs.append(bv)
    return len(new_bvs) - 1

# --- pass 1: images (textures) ---
img_map = {}
for i, img in enumerate(gltf.get('images', [])):
    if 'bufferView' not in img:
        img_map[i] = i; continue
    raw = bv_bytes(bvs[img['bufferView']])
    im = Image.open(io.BytesIO(raw))
    has_alpha = im.mode in ('RGBA', 'LA', 'PA') and im.getextrema()[-1][0] < 250
    if max(im.size) > 1024:
        im = im.copy(); im.thumbnail((1024, 1024), Image.LANCZOS)
    out = io.BytesIO()
    if has_alpha:
        im.save(out, 'PNG', optimize=True); mime = 'image/png'
    else:
        im.convert('RGB').save(out, 'JPEG', quality=85, optimize=True); mime = 'image/jpeg'
    nb = out.getvalue()
    off = add_chunk(nb, 4)
    nbv = {'buffer': 0, 'byteOffset': off, 'byteLength': len(nb)}
    new_bvs.append(nbv)
    img['bufferView'] = len(new_bvs) - 1; img['mimeType'] = mime
    img_map[i] = i
    print(f"image {i}: {len(raw)} -> {len(nb)} ({mime})")

# --- pass 2: accessors / bufferViews for geometry ---
# Map old bv index -> new bv index, converting skin attrs on the fly.
CTYPE_SIZE = {5120:1,5121:1,5122:2,5123:2,5125:4,5126:4}
NTYPE = {'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4,'MAT4':16}
acc_role = {}  # accessor idx -> role
for mesh in gltf['meshes']:
    for prim in mesh['primitives']:
        for role, ai in prim['attributes'].items():
            acc_role[ai] = role

bv_map = {}
for ai, acc in enumerate(accs):
    old_bv = acc.get('bufferView')
    if old_bv is None:
        continue
    role = acc_role.get(ai)
    raw = bv_bytes(bvs[old_bv])
    comp = CTYPE_SIZE[acc['componentType']]; n = NTYPE[acc['type']]
    count = acc['count']
    stride = bvs[old_bv].get('byteStride', comp*n)
    # deinterleave if strided
    if stride != comp*n:
        elems = []
        for k in range(count):
            s = k*stride + acc.get('byteOffset', 0)
            elems.append(raw[s:s+comp*n])
        raw_elems = elems
        base_off = 0
    else:
        base_off = acc.get('byteOffset', 0)
        raw_elems = [raw[base_off + k*comp*n: base_off + (k+1)*comp*n] for k in range(count)]
    new_raw = None; new_ct = acc['componentType']
    if role == 'WEIGHTS_0' and acc['componentType'] == 5126:
        out = bytearray()
        for e in raw_elems:
            vals = struct.unpack('<4f', e)
            s = sum(vals) or 1.0
            q = [max(0, min(255, round(v/s*255))) for v in vals]
            diff = 255 - sum(q); q[q.index(max(q))] += diff
            out += bytes(q)
        new_raw = bytes(out); new_ct = 5121
        acc['normalized'] = True
    elif role == 'JOINTS_0' and acc['componentType'] == 5123:
        out = bytearray()
        for e in raw_elems:
            vals = struct.unpack('<4H', e)
            assert max(vals) < 256, f"joint index {max(vals)} >= 256"
            out += bytes(vals)
        new_raw = bytes(out); new_ct = 5121
    if new_raw is not None:
        off = add_chunk(new_raw, 4)
        nbv = {'buffer': 0, 'byteOffset': off, 'byteLength': len(new_raw)}
        new_bvs.append(nbv)
        acc['bufferView'] = len(new_bvs) - 1; acc['byteOffset'] = 0; acc['componentType'] = new_ct
        if new_ct == 5121 and role == 'WEIGHTS_0':
            acc.pop('min', None); acc.pop('max', None)
        print(f"accessor {ai} ({role}): {count}x{acc['type']} ct {acc['componentType']} converted, {len(raw_elems)*comp*n} -> {len(new_raw)}")
    else:
        key = (old_bv, acc.get('byteOffset', 0))
        if old_bv not in bv_map:
            bv_map[old_bv] = copy_bv(old_bv)
        acc['bufferView'] = bv_map[old_bv]
        # byteOffset stays as-is (relative to copied bv)

# any bufferViews not referenced by accessors/images (e.g. skin IBM) — copy remaining
referenced = set(bv_map.keys()) | {gltf['images'][i]['bufferView'] for i in range(len(gltf.get('images',[])))} if gltf.get('images') else set(bv_map.keys())
# NOTE: image bufferViews were replaced; old image bvs are dropped on purpose.
for skin in gltf.get('skins', []):
    a = accs[skin['inverseBindMatrices']]
    # handled in accessor pass above (it has a bufferView) — nothing to do
gltf['buffers'] = [{'byteLength': new_chunks_total[0]}]
gltf['bufferViews'] = new_bvs

new_bin = b''.join(new_chunks)
while len(new_bin) % 4: new_bin += b'\0'
gltf['buffers'][0]['byteLength'] = len(new_bin)
json_bytes = json.dumps(gltf, separators=(',', ':')).encode()
while len(json_bytes) % 4: json_bytes += b' '
out = struct.pack('<III', 0x46546C67, 2, 12 + 8 + len(json_bytes) + 8 + len(new_bin))
out += struct.pack('<II', len(json_bytes), 0x4E4F534A) + json_bytes
out += struct.pack('<II', len(new_bin), 0x004E4942) + new_bin
open(DST, 'wb').write(out)
print(f"WROTE {DST}: {len(out)} bytes (was {len(data)})")
