"""Create a Road v2.0 project and one video task per clip on a local CVAT (stdlib only).

Usage (from the repo root):
  py scripts/create_tasks.py --clips clip_086 clip_421
Prompts for CVAT username and password. Skips tasks that already exist in the project.
"""

import argparse
import getpass
import json
import mimetypes
import sys
import time
import uuid
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

VIDEO_EXT = {".mp4", ".webm", ".mkv", ".avi", ".mov"}


def call(base, path, token=None, payload=None, body=None, ctype=None, method=None):
    headers = {}
    if token:
        headers["Authorization"] = f"Token {token}"
    if payload is not None:
        body = json.dumps(payload).encode("utf-8")
        ctype = "application/json"
    if ctype:
        headers["Content-Type"] = ctype
    req = Request(f"{base}/api/{path}", data=body, headers=headers, method=method)
    try:
        with urlopen(req, timeout=300) as r:
            raw = r.read()
            return json.loads(raw) if raw else {}
    except HTTPError as e:
        detail = e.read().decode("utf-8", "replace")[:500]
        raise SystemExit(f"CVAT {method or ('POST' if body else 'GET')} /api/{path} -> HTTP {e.code}: {detail}")


def multipart(fields, file_field, file_path):
    boundary = uuid.uuid4().hex
    parts = []
    for k, v in fields.items():
        parts.append(f'--{boundary}\r\nContent-Disposition: form-data; name="{k}"\r\n\r\n{v}\r\n'.encode())
    mime = mimetypes.guess_type(file_path.name)[0] or "application/octet-stream"
    parts.append(
        f'--{boundary}\r\nContent-Disposition: form-data; name="{file_field}"; filename="{file_path.name}"\r\n'
        f"Content-Type: {mime}\r\n\r\n".encode()
    )
    parts.append(file_path.read_bytes())
    parts.append(f"\r\n--{boundary}--\r\n".encode())
    return b"".join(parts), f"multipart/form-data; boundary={boundary}"


def find_video(clips_dir, clip):
    hits = [p for p in clips_dir.iterdir() if p.is_file() and p.stem == clip and p.suffix.lower() in VIDEO_EXT]
    if not hits:
        raise SystemExit(f"Không tìm thấy video {clip}.* trong {clips_dir}")
    return hits[0]


def wait_task(base, token, task_id, rq_id):
    for _ in range(120):
        if rq_id:
            st = call(base, f"requests/{rq_id}", token)
            if st.get("status") == "failed":
                raise SystemExit(f"Task {task_id} lỗi khi xử lý video: {st.get('message')}")
            if st.get("status") == "finished":
                break
        else:
            if call(base, f"tasks/{task_id}", token).get("size"):
                break
        time.sleep(2)
    return call(base, f"tasks/{task_id}", token)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--url", default="http://localhost:8080")
    ap.add_argument("--repo", default=".", help="thư mục repo (có cvat/labels.json và data/clips)")
    ap.add_argument("--project", default="T018 Road v2.0")
    ap.add_argument("--clips", nargs="+", required=True)
    ap.add_argument("--username")
    args = ap.parse_args()
    base = args.url.rstrip("/")
    repo = Path(args.repo)
    labels = json.loads((repo / "cvat" / "labels.json").read_text(encoding="utf-8"))
    clips_dir = repo / "data" / "clips"
    videos = {c: find_video(clips_dir, c) for c in args.clips}

    user = (args.username or input("CVAT username: ")).strip()
    pw = getpass.getpass("CVAT password: ")
    token = call(base, "auth/login", payload={"username": user, "password": pw})["key"]
    del pw

    found = call(base, "projects?" + urlencode({"name": args.project}), token)["results"]
    project = next((p for p in found if p["name"] == args.project), None)
    if project is None:
        project = call(base, "projects", token, payload={"name": args.project, "labels": labels})
        print(f"Tạo project #{project['id']} {args.project}")
    else:
        print(f"Dùng project có sẵn #{project['id']} {args.project}")
    pid = project["id"]

    existing = call(base, "tasks?" + urlencode({"project_id": pid, "page_size": 200}), token)["results"]
    names = {t["name"] for t in existing}
    for clip, video in videos.items():
        if clip in names:
            print(f"Bỏ qua {clip}: task đã có trong project")
            continue
        task = call(base, "tasks", token, payload={"name": clip, "project_id": pid})
        body, ctype = multipart({"image_quality": "95", "use_cache": "true"}, "client_files[0]", video)
        resp = call(base, f"tasks/{task['id']}/data", token, body=body, ctype=ctype)
        info = wait_task(base, token, task["id"], resp.get("rq_id"))
        print(f"Tạo task #{task['id']} {clip} ({video.name}): {info.get('size')} frame")
        print(f"  {base}/tasks/{task['id']}")
        if info.get("size") != 50:
            print(f"  [CẢNH BÁO] clip có {info.get('size')} frame, lab yêu cầu 50", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
