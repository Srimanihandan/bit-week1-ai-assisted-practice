#!/bin/sh
set -eu
lab=$(mktemp -d)
trap 'rm -f "$lab/edge/reading.txt" "$lab/edge/checked.txt"; rmdir "$lab/edge" "$lab"' EXIT
cd "$lab"
set -x
mkdir edge
cd edge
printf 'A1=27\n' > reading.txt
ls
cat reading.txt
mv reading.txt checked.txt
ls
test -f checked.txt
cd ..
set +x
echo "File navigation and rename passed."
