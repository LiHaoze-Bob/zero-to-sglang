#!/bin/sh
set -eu

# Use the Python environment of the locally installed Modal CLI.
exec "$(uv tool dir)/modal/bin/python" - "$@" <<'PY'
import argparse
import json
import subprocess
import sys
from pathlib import Path
from uuid import uuid4

import modal
from modal.stream_type import StreamType

parser = argparse.ArgumentParser(usage="%(prog)s [--id CONTAINER_ID] FILE [ARG ...]",
                                 prog="./scripts/run-modal.sh")
parser.add_argument("--id", help="选择指定的运行中容器")
parser.add_argument("file", type=Path, help="本地 Python 脚本")
parser.add_argument("args", nargs=argparse.REMAINDER)
opts = parser.parse_args()
if not opts.file.is_file():
    parser.error(f"找不到文件：{opts.file}")

listing = subprocess.check_output(["modal", "container", "list", "--json"], text=True)
shells = [row for row in json.loads(listing) if row["app_name"] == "modal shell"]
if opts.id:
    shells = [row for row in shells if row["container_id"] == opts.id]
if not shells:
    sys.exit("没有找到匹配的运行中 Modal shell。请确认 ./scripts/start-modal.sh 已启动。")
if len(shells) > 1:
    for row in shells:
        print(row["container_id"], row["start_time"], file=sys.stderr)
    sys.exit("有多个 Modal shell。请用 ./scripts/run-modal.sh --id 容器ID 文件名 选择。")

target = shells[0]
sandboxes = list(modal.Sandbox.list(app_id=target["app_id"]))
if len(sandboxes) != 1:
    sys.exit("无法唯一确定这个 Modal shell 的 Sandbox，请检查容器是否仍在运行。")
sandbox = sandboxes[0]
print(f'{opts.file.name} → {target["container_id"]}', file=sys.stderr, flush=True)

directory = f"/tmp/modal-python-{uuid4().hex}"
remote_file = f"{directory}/{opts.file.name}"
try:
    sandbox.filesystem.copy_from_local(opts.file, remote_file)
    process = sandbox.exec("python3", "-u", remote_file, *opts.args,
                           stdout=StreamType.STDOUT, stderr=StreamType.STDOUT)
    status = process.wait()
finally:
    try:
        sandbox.filesystem.remove(directory, recursive=True)
    except modal.exception.SandboxFilesystemNotFoundError:
        pass
sys.exit(status)
PY
