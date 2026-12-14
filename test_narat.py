"""Synthetic ZIP fixture only. No real document or personal data required."""
import struct
import zlib
from unittest.mock import patch
from narat import *


def chunk(tag, data):
    return struct.pack(">I", len(data))+tag+data+struct.pack(">I", zlib.crc32(tag+data))


with tempfile.TemporaryDirectory() as tmp:
    root = Path(tmp)
    png = root / "test.png"
    jpg = root / "test.jpg"
    png.write_bytes(b"\x89PNG\r\n\x1a\n"+chunk(b"IHDR", struct.pack(">IIBBBBB", 1600, 900, 8, 2, 0, 0, 0))
                    +chunk(b"IDAT", zlib.compress((b"\0"+b"\x18\x42\xa7"*1600)*900))+chunk(b"IEND", b""))
    run("/usr/bin/sips", "-s", "format", "jpeg", str(png), "--out", str(jpg))
    source, result = root / "test.hwpx", root / "small.hwpx"
    with zipfile.ZipFile(source, "w") as z:
        z.writestr("mimetype", b"application/hwp+zip")
        z.writestr("Contents/section0.xml", b"<section/>")
        z.write(jpg, "BinData/image1.jpg")
    original = source.read_bytes()
    inspect(source)
    optimize(source, result, 800)
    assert source.read_bytes() == original and result.stat().st_size < len(original)
    with zipfile.ZipFile(result) as z:
        assert z.read("Contents/section0.xml") == b"<section/>"
        jpg.write_bytes(z.read("BinData/image1.jpg"))
        assert "pixelWidth: 800" in run("/usr/bin/sips", "-g", "pixelWidth", str(jpg))
    try:
        optimize(source, result, 800)
    except ValueError:
        pass
    else:
        raise AssertionError("overwrite")
    optimize(source, root / "unchanged.hwpx", 2400)
    assert not (root / "unchanged.hwpx").exists()
    with patch("narat.run", return_value="12.5 2048"):
        monitor(123, 1)
    print("PASS")
