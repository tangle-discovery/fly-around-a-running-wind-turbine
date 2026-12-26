#!/bin/sh
# Builds the flying page from the turbine's own programs. Needs git, Python 3, Node 20 or newer with npm, the network once, and about 1 GB of free disk.
# ./build/build.sh [FOLDER]   FOLDER is where the turbine is fetched to; without it, build/turbine
set -e
here=$(cd "$(dirname "$0")" && pwd); to=${1:-$here/turbine}
commit=44382424ecba273d5364a744ecc2224863b2d754   # the turbine as it was published on 26 December 2026
if [ ! -d "$to/.git" ]; then
  git clone --no-checkout https://github.com/tangle-discovery/ride-the-tip.git "$to"
  git -C "$to" checkout -q --detach $commit
fi
python3 "$here/add_the_flyer.py" "$to"
(cd "$to/page" && npm ci --no-audit --no-fund)
(cd "$to" && DISCO=1 node page/build.mjs)
echo "built: $to/page/disco.html"
