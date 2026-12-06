#!/usr/bin/env bash
set -eu
lake exe cache get
lake build
lake env lean AHMVCore.lean
echo 'all files checked'
