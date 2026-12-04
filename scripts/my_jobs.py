"""List CVAT jobs assigned to the signed-in member."""

import argparse
import getpass
import json
import sys
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode, urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        # Use the final CVAT URL so login credentials stay on that server.
        return None


def api_request(opener, base, path, *, token=None, payload=None):
    headers = {}
    body = None
    if payload is not None:
        headers["Content-Type"] = "application/json"
        body = json.dumps(payload).encode("utf-8")
    if token:
        headers["Authorization"] = f"Token {token}"
    with opener.open(Request(f"{base}/api/{path}", data=body, headers=headers), timeout=15) as response:
        return json.load(response)


def main():
    parser = argparse.ArgumentParser(description="Show the CVAT jobs assigned to your own account.")
    parser.add_argument("--url", required=True, help="Base URL of the shared CVAT server")
    parser.add_argument("--username", "--mssv", help="CVAT username or MSSV, prompted if omitted")
    parser.add_argument("--project-id", type=int, help="Limit the list to one CVAT project")
    args = parser.parse_args()
    base = args.url.rstrip("/")
    try:
        parts = urlsplit(base)
        if (
            parts.scheme not in {"http", "https"} or not parts.hostname
            or parts.username is not None or parts.query or parts.fragment
        ):
            parser.error("--url must be the base HTTP(S) URL of CVAT")
    except ValueError:
        parser.error("--url must be the base HTTP(S) URL of CVAT")
    if args.project_id is not None and args.project_id <= 0:
        parser.error("--project-id must be positive")

    opener = build_opener(NoRedirect())
    try:
        username = (args.username or input("MSSV / CVAT username: ")).strip()
        if not username:
            parser.error("Username cannot be empty")
        password = getpass.getpass("CVAT password: ")
        login = api_request(opener, base, "auth/login", payload={"username": username, "password": password})
        del password
        token = login["key"]
        caller = api_request(opener, base, "users/self", token=token)
        query = {"assignee": caller["username"], "page_size": 100, "page": 1}
        if args.project_id is not None:
            query["project_id"] = args.project_id
        jobs = []
        while True:
            page = api_request(opener, base, "jobs?" + urlencode(query), token=token)
            jobs.extend(job for job in page["results"] if (job.get("assignee") or {}).get("id") == caller["id"])
            if not page.get("next"):
                break
            query["page"] += 1
    except HTTPError as error:
        if error.code in {400, 401, 403}:
            print(f"CVAT rejected the login or access (HTTP {error.code}). Check your account and project access.", file=sys.stderr)
        elif 300 <= error.code < 400:
            print("CVAT redirected the request. Use the final server URL shown in your browser.", file=sys.stderr)
        else:
            print(f"CVAT request failed (HTTP {error.code}).", file=sys.stderr)
        return 1
    except (URLError, TimeoutError, ValueError, TypeError, KeyError, EOFError) as error:
        print(f"Unable to read CVAT jobs ({type(error).__name__}). Check the server URL and connection.", file=sys.stderr)
        return 1

    if not jobs:
        print(f"No jobs are assigned to {caller['username']} in this view.")
    for job in sorted(jobs, key=lambda item: item["id"]):
        print(f"{job['id']}  {job.get('task_name') or job['task_id']}  "
              f"{job['stage']}/{job['state']}  {job['frame_count']} frames")
        print(f"  {base}/tasks/{job['task_id']}/jobs/{job['id']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
