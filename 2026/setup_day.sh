#!/bin/bash

if [[ $# -lt  1 ]]; then
    echo "Usage: $0 <day>" >&2
    exit 1
fi

DAY="$1"
mkdir -p "day$DAY"
cd "day$DAY"

touch __init__.py input1.txt input2.txt part1.py part2.py q.txt