"""Read only the named archives. Match each icon against its sheet in memory."""
import hashlib
import io
import json
from pathlib import Path
import re
import struct
import zipfile
import zlib

LIMIT = 128 * 1024 * 1024


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def pixels(data, size=None):
    """Decode non-interlaced RGBA8 studio exports with bounded inflation."""
    require(data.startswith(b"\x89PNG\r\n\x1a\n"), "invalid PNG")
    pos = 8
    stream = bytearray()
    while True:
        n, tag = struct.unpack_from(">I4s", data, pos)
        body = data[pos+8:pos+8+n]
        crc, = struct.unpack_from(">I", data, pos+8+n)
        require(crc == zlib.crc32(data[pos+4:pos+8+n]), "PNG checksum error")
        if pos == 8:
            w, h = struct.unpack(">II5x", body)
            require(tag == b"IHDR" and body[8:] == bytes([8,6,0,0,0]), "expected RGBA8 sheet or icon")
            require(0 < w*h <= 1048576 and (not size or size == w == h), "wrong dimensions")
        elif tag == b"IDAT":
            stream.extend(body)
        elif tag == b"IEND":
            require(not n and pos+12 == len(data), "bad PNG end")
            break
        else:
            require(tag[0] & 32 or tag == b"PLTE", "unexpected PNG chunk")
        pos += n+12
    stride = 4*w
    total = h*(stride+1)
    obj = zlib.decompressobj()
    raw = obj.decompress(stream,total+1)
    require(obj.eof and not obj.unused_data and len(raw)==total, "incomplete PNG")
    rows = []
    prev = bytes(stride)
    for i in range(0,total,stride+1):
        kind = raw[i]
        require(kind <= 4, "unknown PNG filter")
        row = bytearray(raw[i+1:i+1+stride])
        if kind:
            for j in range(stride):
                a = row[j-4] if j >= 4 else 0
                b = prev[j]
                if kind == 1:
                    pred = a
                elif kind == 2:
                    pred = b
                elif kind == 3:
                    pred = (a+b)//2
                else:
                    c = prev[j-4] if j >= 4 else 0
                    da, db, dc = abs(b-c), abs(a-c), abs(a+b-2*c)
                    pred = a if da <= db and da <= dc else b if db <= dc else c
                row[j] = (row[j]+pred) & 255
        rows.append(row)
        prev = row
    return rows


def check_archive(f):
    names = f.namelist()
    require(len(set(names))==len(names), "duplicate ZIP entry")
    require(sum(i.file_size for i in f.infolist()) <= LIMIT, "expanded archive too large")
    require(f.testzip() is None, "ZIP checksum error")
    return set(names)


def single(f, key, p):
    terms = f.read(p["license_path"]).decode("utf-8-sig")
    require(p["licence_title"].lower() in terms.lower() and "licen" in terms.lower(), key+" licence missing or incorrect")
    d = p["icon_dir"].split("/")
    if d[1] == "sprites":
        base = d[0]+"/sheets/"+d[2]
        sheet = pixels(f.read(base+".png"))
        frames = json.loads(f.read(base+".json"))["frames"]
        coords = {k[5:]:(v["frame"]["x"],v["frame"]["y"]) for k,v in frames.items() if k.startswith("icon_")}
    else:
        base = d[0]+"/iconset/"
        sheet = pixels(f.read(base+"IconSet.png"))
        index = f.read(base+"INDEX.md").decode()
        coords = {name:(int(i)%16*32,int(i)//16*32) for i,name in
                  re.findall(r"\|\s*(\d+)\s*\|\s*\d+\s*\|\s*\d+\s*\|\s*(\w+)\s*\|",index)}
    seen = set()
    for name, size in p["pack"].items():
        path = p["icon_dir"]+"/"+name+".png"
        icon = pixels(f.read(path),size)
        x,y = coords[name]
        require(min(x,y)>=0 and (x,y) not in seen, "bad sheet coordinates for "+name)
        seen.add((x,y))
        require(any(any(row[3::4]) for row in icon) and
                icon == [row[4*x:4*(x+size)] for row in sheet[y:y+size]], "sheet mismatch for "+path)


def identify(data, catalog, expected=None):
    themes = catalog["themes"]
    sha = hashlib.sha256(data).hexdigest()
    for key,p in themes.items():
        if sha == p["archive_sha256"]:
            require(expected in (None,key), "wrong nested pack")
            return {key:data}
    with zipfile.ZipFile(io.BytesIO(data)) as f:
        names = check_archive(f)
        nested = {s for s in names if s.lower().endswith(".zip")}
        if nested and not expected:
            for part in catalog["bundle_files"]:
                if nested == set(part["nested"].values()):
                    sources = {}
                    for key,name in part["nested"].items():
                        sources.update(identify(f.read(name), catalog, key))
                    return sources
            raise ValueError("unknown or incomplete World Pixel UI bundle part")
        matches = [k for k,p in themes.items() if p["license_path"] in names]
        require(len(matches)==1 and expected in (None,matches[0]), "expected a studio pack with its licence and sheet")
        key = matches[0]
        single(f,key,themes[key])
        return {key:data}


def read_packs(paths,catalog):
    sources = {}
    for path in paths:
        path = Path(path)
        try:
            require(path.stat().st_size <= LIMIT,"archive too large")
            sources.update(identify(path.read_bytes(),catalog))
        except (ValueError,KeyError,IndexError,TypeError,AttributeError,RuntimeError,EOFError,
                struct.error,zlib.error,OSError,zipfile.BadZipFile) as exc:
            raise ValueError(f"{path.name}: unrecognized or damaged pack ({str(exc).splitlines()[0] if str(exc) else 'bad data'}). Use the complete studio ZIP.") from None
    return sources