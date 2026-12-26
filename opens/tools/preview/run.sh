#!/bin/bash
# run.sh sheetname cols jobs... : shoot and lay out
n=$1; c=$2; shift 2; rm -f /tmp/o/out/*; cd /tmp/o; node shoot.cjs "$@"; for j in "$@"; do py sheet.py $(basename $j .json) $c; done
