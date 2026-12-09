#!/bin/sh
set -eu

exec modal shell --gpu L4 --memory 16384 \
    --image lmsysorg/sglang:v0.5.6.post2-cu129-amd64-runtime "$@"
