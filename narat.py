"""Local macOS tools for Hangul documents. Python 3.9+, standard library."""
import argparse
import csv
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import time
import zipfile


def run(*args):
    return subprocess.check_output(args, text=True, stderr=subprocess.STDOUT).strip()


def images(archive):
    entries = archive.infolist()
    if len(entries) > 10000 or sum(i.file_size for i in entries) > 512*1024**2:
        raise ValueError("예제 처리 한도 초과 (10,000개 또는 압축 해제 후 512 MiB)")
    if len(set(archive.namelist())) != len(entries) or any(i.flag_bits & 1 for i in entries):
        raise ValueError("중복 항목 또는 암호화 문서는 지원하지 않습니다.")
    if archive.read("mimetype").strip() != b"application/hwp+zip":
        raise ValueError("HWPX 형식을 확인하세요.")
    return sorted((i for i in entries if i.filename.lower().startswith("bindata/")
                   and not i.is_dir()), key=lambda i: -i.file_size)


def inspect(path):
    print(f"{path.name!r}  {path.stat().st_size:,} bytes")
    if path.suffix.lower() == ".hwp":
        print("HWP 바이너리 형식은 파일 크기만 표시합니다.")
        return
    with zipfile.ZipFile(path) as z:
        items = images(z)
        print(f"BinData {len(items)}개, 압축 전 {sum(i.file_size for i in items):,} bytes")
        for item in items[:10]:
            print(f"{item.file_size:12,}  {item.filename!r}")


def shrink(data, limit, directory):
    if not data.startswith(b"\xff\xd8"):
        return data
    src, dst = directory / "source.jpg", directory / "result.jpg"
    src.write_bytes(data)
    info = run("/usr/bin/sips", "-g", "pixelWidth", "-g", "pixelHeight", str(src))
    dims = re.findall(r"pixel(?:Width|Height):\s*(\d+)", info)
    if len(dims) != 2 or max(map(int, dims)) <= limit:
        return data
    dst.unlink(missing_ok=True)
    run("/usr/bin/sips", "-Z", str(limit), str(src), "--out", str(dst))
    result = dst.read_bytes()
    if not result.startswith(b"\xff\xd8"):
        raise ValueError("JPEG 변환 실패")
    return result if len(result) < len(data) else data


def optimize(path, output, limit):
    if path.suffix.lower() != ".hwpx" or output.suffix.lower() != ".hwpx":
        raise ValueError("최적화는 .hwpx 파일만 지원합니다.")
    if output.exists():
        raise ValueError("기존 파일은 덮어쓰지 않습니다.")
    with tempfile.TemporaryDirectory(dir=output.parent) as tmp:
        directory = Path(tmp)
        candidate = directory / "candidate.hwpx"
        changed = set()
        with zipfile.ZipFile(path) as z:
            targets = {i.filename for i in images(z) if i.filename.lower().endswith((".jpg", ".jpeg"))}
            if any("signature" in n.lower() for n in z.namelist()):
                raise ValueError("전자서명 관련 항목이 있어 중단합니다.")
            with zipfile.ZipFile(candidate, "w") as out:
                out.comment = z.comment
                for item in z.infolist():
                    data = z.read(item)
                    if item.filename in targets:
                        reduced = shrink(data, limit, directory)
                        if reduced != data:
                            changed.add(item.filename)
                            data = reduced
                    out.writestr(item, data)
        before, after = path.stat().st_size, candidate.stat().st_size
        if not changed or after >= before:
            print("용량 절감 효과가 없어 사본을 만들지 않았습니다.")
            return
        with zipfile.ZipFile(path) as original, zipfile.ZipFile(candidate) as result:
            if result.testzip() or result.namelist() != original.namelist():
                raise ValueError("ZIP 검증 실패")
            for name in original.namelist():
                if name not in changed and original.read(name) != result.read(name):
                    raise ValueError("원본 항목 검증 실패")
        os.link(candidate, output)
        print(f"JPEG {len(changed)}개 축소 · {before:,} → {after:,} bytes ({1-after/before:.1%} 감소)")


def monitor(pid, count):
    writer = csv.writer(sys.stdout)
    writer.writerow(["elapsed_s", "pid", "cpu_percent", "rss_MiB"])
    start = time.monotonic()
    for i in range(count):
        cpu, rss = run("/bin/ps", "-p", str(pid), "-o", "%cpu=,rss=").split()
        writer.writerow([round(time.monotonic()-start, 2), pid, cpu, round(int(rss)/1024, 2)])
        sys.stdout.flush()
        if i+1 < count:
            time.sleep(1)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="mode", required=True)
    commands.add_parser("inspect").add_argument("file", type=Path)
    opt = commands.add_parser("optimize")
    opt.add_argument("file", type=Path)
    opt.add_argument("output", type=Path)
    opt.add_argument("--max-edge", type=int, default=2400)
    mon = commands.add_parser("monitor")
    mon.add_argument("pid", type=int)
    mon.add_argument("--samples", type=int, default=30)
    a = parser.parse_args()
    if a.mode == "inspect":
        inspect(a.file)
    elif a.mode == "optimize":
        if not 800 <= a.max_edge <= 12000:
            parser.error("--max-edge 범위는 800~12000입니다.")
        optimize(a.file, a.output, a.max_edge)
    else:
        if a.pid <= 0 or not 1 <= a.samples <= 3600:
            parser.error("양의 PID와 1~3600 사이의 샘플 수를 입력하세요.")
        monitor(a.pid, a.samples)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, zipfile.BadZipFile, RuntimeError,
            subprocess.CalledProcessError) as error:
        sys.exit(f"처리 중단 · {error}")
