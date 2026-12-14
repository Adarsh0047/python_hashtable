#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONHASHSEED=1
exec "${VIRTUAL_ENV:-$(cd ../../.venv && pwd)}/bin/python" -m pytest "$@"
