#!/bin/sh
set -eu
export TEST_MODE=1
pytest -q
