#!/bin/sh
set -eu
umask 077
state=$(mktemp -d)
trap 'rm -f "$state/jobs.db" "$state/jobs.db-shm" "$state/jobs.db-wal" "$state/jobs.db.lock"; rmdir "$state"' EXIT
export FP_WASM=examples/square.wat
bin=${FLASHPOINT_BIN:-target/debug/flashpoint}
printf '%s' '[{"id":"square-12","wasm":12}]' | "$bin" run "$state/jobs.db"
"$bin" get "$state/jobs.db" square-12