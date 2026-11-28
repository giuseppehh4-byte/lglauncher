import os
import json
import re
from datetime import datetime

RELEASES_DIR = os.path.join("public", "releases")
MANIFEST_PATH = os.path.join(RELEASES_DIR, "versions.json")

def format_size(bytes_size):
    for unit in ["B", "KB", "MB", "GB"]:
        if bytes_size < 1024:
            return f"{bytes_size:.1f} {unit}"
        bytes_size /= 1024
    return f"{bytes_size:.1f} TB"

def extract_version(filename):
    match = re.search(r'(\d+\.\d+(?:\.\d+)?)', filename)
    return match.group(1) if match else "1.0.0"

def main():
    existing_notes = {}
    if os.path.exists(MANIFEST_PATH):
        try:
            with open(MANIFEST_PATH, "r", encoding="utf-8") as f:
                old_data = json.load(f)
                for item in old_data.get("files", []):
                    existing_notes[item["filename"]] = {
                        "notes": item.get("notes", ""),
                        "channel": item.get("channel", "Release")
                    }
        except Exception:
            pass

    exe_files = [
        f for f in os.listdir(RELEASES_DIR)
        if f.lower().endswith((".exe", ".msi", ".zip", ".dmg", ".appimage"))
    ]
    exe_files.sort(key=lambda x: os.path.getmtime(os.path.join(RELEASES_DIR, x)), reverse=True)

    files_list = []
    for fname in exe_files:
        fpath = os.path.join(RELEASES_DIR, fname)
        stat = os.stat(fpath)
        ver = extract_version(fname)
        mtime = datetime.fromtimestamp(stat.st_mtime).strftime("%d/%m/%Y")
        meta = existing_notes.get(fname, {})
        channel = "Beta" if "beta" in fname.lower() else ("Snapshot" if "snap" in fname.lower() else meta.get("channel", "Release"))
        notes = meta.get("notes") or f"Build desktop LGLauncher v{ver} per Windows."

        files_list.append({
            "version": ver,
            "filename": fname,
            "size": format_size(stat.st_size),
            "date": mtime,
            "channel": channel,
            "notes": notes,
            "demo": False
        })

    if not files_list:
        files_list.append({
            "version": "1.0.0",
            "filename": "LGLauncher-Setup-1.0.0.exe",
            "size": "84.5 MB",
            "date": datetime.now().strftime("%d/%m/%Y"),
            "channel": "Release",
            "notes": "Inserisci il tuo file .exe in public/releases/ ed esegui AGGIORNA_VERSIONI.bat + firebase deploy.",
            "demo": True
        })

    manifest = {
        "updatedAt": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "latest": files_list[0]["version"],
        "files": files_list
    }

    with open(MANIFEST_PATH, "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)

    print(f"[OK] Aggiornato {MANIFEST_PATH} con {len(files_list)} file trovati.")

if __name__ == "__main__":
    main()
