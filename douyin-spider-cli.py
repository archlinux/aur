#!/usr/bin/env python
"""douyin-spider CLI — command-line interface for DouYin_Spider.

Subcommands:
  user-info <url>        Fetch a user's profile info.
  user-works <url>       Fetch all works of a user.
  work-info <url>        Fetch a single work's info.
  search-work <query>     Search works (with --num, --sort, --time filters).
  search-user <query>    Search users.
  search-live <query>     Search live rooms.
  comments <url>         Fetch all comments of a work.
  export-private         Export private chat history (delegates to upstream private_history.py).
  live <live_id>         Monitor a live room (delegates to dy_live/server.py).

Global options:
  --output json|excel|media|all   What to save (default: json, prints to stdout).
  --data-dir DIR                  Override data directory (default: ~/.local/share/douyin-spider).
  --env-file PATH                 Override env file (default: /etc/douyin-spider/env).
"""
import argparse
import json
import os
import sys

# Ensure /opt/douyin-spider-git is on PYTHONPATH (the wrapper also sets this,
# but keep it robust for direct invocation).
sys.path.insert(0, "/opt/douyin-spider-git")

from dotenv import load_dotenv


def main():
    parser = argparse.ArgumentParser(
        prog="douyin-spider",
        description="Douyin data crawler CLI",
    )
    parser.add_argument("--env-file", default="/etc/douyin-spider/env",
                        help="path to env file (default: /etc/douyin-spider/env)")
    parser.add_argument("--data-dir", default=os.environ.get(
        "DY_DATA_DIR", os.path.expanduser("~/.local/share/douyin-spider")),
        help="data directory for downloads/exports (default: ~/.local/share/douyin-spider)")
    parser.add_argument("--output", choices=["json", "excel", "media", "all"], default="json",
                        help="output format (default: json to stdout)")

    sub = parser.add_subparsers(dest="command", required=True)

    p_user = sub.add_parser("user-info", help="fetch user profile")
    p_user.add_argument("url", help="user profile URL")

    p_userw = sub.add_parser("user-works", help="fetch all works of a user")
    p_userw.add_argument("url", help="user profile URL")

    p_work = sub.add_parser("work-info", help="fetch single work info")
    p_work.add_argument("url", help="work URL")

    p_sw = sub.add_parser("search-work", help="search works")
    p_sw.add_argument("query", help="search keyword")
    p_sw.add_argument("--num", type=int, default=20)
    p_sw.add_argument("--sort", default="0", help="0=综合 1=最多点赞 2=最新发布")
    p_sw.add_argument("--time", default="0", help="0=不限 1=一天 7=一周 180=半年")
    p_sw.add_argument("--duration", default="", help="0-1 一分钟内, 1-5 1-5分钟内, 5-10000 5分钟以上")
    p_sw.add_argument("--range", default="0", help="0=不限 1=最近看过 2=还未看过 3=关注的人")
    p_sw.add_argument("--type", default="0", help="0=不限 1=视频 2=图文")

    p_su = sub.add_parser("search-user", help="search users")
    p_su.add_argument("query")
    p_su.add_argument("--num", type=int, default=20)

    p_sl = sub.add_parser("search-live", help="search live rooms")
    p_sl.add_argument("query")
    p_sl.add_argument("--num", type=int, default=20)

    p_c = sub.add_parser("comments", help="fetch all comments of a work")
    p_c.add_argument("url", help="work URL")

    sub.add_parser("export-private", help="export private chat history")

    p_live = sub.add_parser("live", help="monitor a live room")
    p_live.add_argument("live_id", help="live room ID (number from live.douyin.com/xxxx)")
    p_live.add_argument("--interval", type=int, default=10)

    args = parser.parse_args()

    # Load env before importing upstream modules (they may trigger auth).
    load_dotenv(dotenv_path=args.env_file, override=False)
    os.environ["DY_DATA_DIR"] = args.data_dir

    # Import in upstream order to avoid circular imports.
    from dy_apis.douyin_api import DouyinAPI
    import utils.common_util as _cu

    # Patch init() to use our data dir.
    def _patched_init():
        media = os.path.join(args.data_dir, "media_datas")
        excel = os.path.join(args.data_dir, "excel_datas")
        for p in (media, excel):
            os.makedirs(p, exist_ok=True)
        cookies = _cu.load_env()
        return cookies, {"media": media, "excel": excel}
    _cu.init = _patched_init

    auth, base_path = _cu.init()

    def check_response(resp):
        """Raise a friendly error if the API returned a non-data status."""
        if isinstance(resp, dict):
            status = resp.get("status_code")
            if status and status != 0:
                msg = resp.get("status_msg", "未知错误")
                raise SystemExit(f"API 返回错误 (status_code={status}): {msg}\n"
                                 f"请检查 /etc/douyin-spider/env 中的 DY_COOKIES 是否有效。")
        return resp

    def print_json(obj):
        print(json.dumps(obj, ensure_ascii=False, indent=2, default=str))

    def save_excel(work_list, name):
        if args.output in ("excel", "all"):
            from utils.data_util import save_to_xlsx
            path = os.path.join(base_path["excel"], f"{name}.xlsx")
            save_to_xlsx(work_list, path)
            print(f"Excel saved: {path}", file=sys.stderr)

    def download_media(work_list, label):
        if args.output in ("media", "all"):
            from utils.data_util import download_work
            for w in work_list:
                try:
                    download_work(w, base_path["media"], "media")
                except Exception as e:
                    print(f"download failed: {e}", file=sys.stderr)

    if args.command == "user-info":
        data = DouyinAPI.get_user_info(auth, args.url)
        check_response(data)
        print_json(data.get("user", data))

    elif args.command == "user-works":
        works = DouyinAPI.get_user_all_work_info(auth, args.url)
        check_response(works)
        print_json(works)
        save_excel(works, "user_works")
        download_media(works, "user_works")

    elif args.command == "work-info":
        data = DouyinAPI.get_work_info(auth, args.url)
        check_response(data)
        info = data.get("aweme_detail", data)
        print_json(info)

    elif args.command == "search-work":
        # search_some_general_work loops internally; probe the first page first.
        probe = DouyinAPI.search_general_work(auth, args.query, args.sort, args.time,
                                              filter_duration=args.duration,
                                              search_range=args.range, content_type=args.type)
        check_response(probe)
        works = DouyinAPI.search_some_general_work(
            auth, args.query, args.num, args.sort, args.time,
            filter_duration=args.duration, search_range=args.range, content_type=args.type)
        print_json(works)
        save_excel(works, f"search_{args.query}")
        download_media(works, f"search_{args.query}")

    elif args.command == "search-user":
        probe = DouyinAPI.search_user(auth, args.query)
        check_response(probe)
        users = DouyinAPI.search_some_user(auth, args.query, args.num)
        print_json(users)

    elif args.command == "search-live":
        probe = DouyinAPI.search_live(auth, args.query)
        check_response(probe)
        lives = DouyinAPI.search_some_live(auth, args.query, args.num)
        print_json(lives)

    elif args.command == "comments":
        comments = DouyinAPI.get_work_all_comment(auth, args.url)
        check_response(comments)
        print_json(comments)

    elif args.command == "export-private":
        # Delegate to upstream private_history.py
        import runpy
        sys.argv = ["private_history"] + sys.argv[2:]
        runpy.run_module("private_history", run_name="__main__")

    elif args.command == "live":
        # Delegate to upstream dy_live/server.py
        import runpy
        sys.argv = ["dy_live.server"] + [args.live_id, "--interval", str(args.interval)]
        runpy.run_module("dy_live.server", run_name="__main__")


if __name__ == "__main__":
    main()
