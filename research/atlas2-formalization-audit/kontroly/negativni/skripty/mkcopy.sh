#!/usr/bin/env bash
# Usage: mkcopy.sh BASE DEST
# Copy a built PR #34 tree (lean, lean-real, lean-cert). Mathlib & co. in
# lean-real/.lake/packages are hard-linked (never rebuilt), the rest is copied.
set -euo pipefail
base=$1; dest=$2
test ! -e "$dest"
mkdir -p "$dest/lean-real/.lake"
cp -a "$base/lean" "$base/lean-cert" "$dest/"
tar -C "$base/lean-real" --exclude=./.lake -cf - . | tar -C "$dest/lean-real" -xf -
cp -a "$base/lean-real/.lake/build" "$base/lean-real/.lake/config" "$dest/lean-real/.lake/"
cp -al "$base/lean-real/.lake/packages" "$dest/lean-real/.lake/packages"
