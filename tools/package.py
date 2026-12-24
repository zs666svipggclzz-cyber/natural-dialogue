"""Build the two portable skill ZIPs with the Python standard library."""
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
import hashlib
import re
import sys

ROOT = Path(__file__).resolve().parent.parent
REFS = ["context-recovery.md", "conversation-examples.md", "judgment-examples.md"]

def build(language, out):
    en = language == "en"
    src = ROOT / "english" if en else ROOT
    files = {
        "SKILL.md": src / ("SKILL.en.md" if en else "SKILL.md"),
        "agents/openai.yaml": src / "agents/openai.yaml",
        "evals/test-cases.md": src / ("test-cases.md" if en else "evals/test-cases.md"),
        **{"references/" + f: src / "references" / f for f in REFS},
    }
    skill = files["SKILL.md"].read_text(encoding="utf-8")
    if not skill.startswith("---\nname: natural-dialogue\n") or set(re.findall(
            r"\]\((references/[^)]+)\)", skill)) != {"references/" + f for f in REFS}:
        raise ValueError("Check skill metadata and references")
    archive = out / f"natural-dialogue-{language}.zip"
    with ZipFile(archive, "w") as z:
        for name, path in sorted({**files, "LICENSE": ROOT / "LICENSE"}.items()):
            info = ZipInfo(name if name == "LICENSE" else "natural-dialogue/" + name)
            info.external_attr = 0o100644 << 16
            data = path.read_text(encoding="utf-8").encode("utf-8")
            # Match the original Windows UI metadata byte for byte for existing installs.
            if not en and name == "agents/openai.yaml":
                data = data.replace(b"\n", b"\r\n")
            z.writestr(info, data, compress_type=ZIP_DEFLATED)
    return hashlib.sha256(archive.read_bytes()).hexdigest() + "  " + archive.name

if __name__ == "__main__":
    out = Path(sys.argv[1]) if len(sys.argv)>1 else ROOT.parent / "nd-distribution"
    out.mkdir(exist_ok=True, parents=True)
    sums = [build(language, out) for language in ("zh", "en")]
    (out / "SHA256SUMS.txt").write_bytes(("\n".join(sums)+"\n").encode("ascii"))
    print("\n".join(sums))
