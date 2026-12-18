"""Unpack a downloaded archive of a repository that has no git history, and pin it by a hash of its file list.

    python -I -X utf8 research/paper/snapshot_zip.py <archive.zip> <copy folder> <manifest file> "<where and when it was taken>"

Writes every file under the copy folder, the manifest (one line per file: sha256, size, path) and a `.pinned-commit`
file in the copy: the sha1 of the manifest, the date given, and the note. The codebook and check_quotes.py read that
file as the copy's version. It is a hash of the snapshot, not a git commit, and the paper says so.
"""
import hashlib, os, sys, zipfile

if __name__ == "__main__":
    if len(sys.argv) != 5:
        sys.exit(__doc__)
    archive, dest, manifest, note = sys.argv[1:]
    lines = []
    with zipfile.ZipFile(archive) as z:
        for info in sorted(z.infolist(), key=lambda i: i.filename):
            name = info.filename
            parts = name.split("/")
            # an archive from the network: no absolute path, no drive, no step out of the copy folder
            assert not name.startswith("/") and ":" not in name and ".." not in parts and "\\" not in name, name
            if info.is_dir():
                continue
            data = z.read(info)
            out = os.path.join(dest, *parts)
            os.makedirs(os.path.dirname(out), exist_ok=True)
            open(out, "wb").write(data)
            lines.append(f"{hashlib.sha256(data).hexdigest()} {len(data)} {name}\n")
    text = "".join(lines)
    open(manifest, "w", encoding="utf-8", newline="\n").write(text)
    pin = hashlib.sha1(text.encode("utf-8")).hexdigest()
    open(os.path.join(dest, ".pinned-commit"), "w", encoding="utf-8", newline="\n").write(f"{pin} {note}\n")
    print(len(lines), "files;", pin)
