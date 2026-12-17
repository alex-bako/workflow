#!/bin/bash
set -eu
find /tests /logs/verifier -mindepth 1 -delete
cd /app
rm -f setup.sh
sha256sum Progress.md names.mjs names.test.mjs > /var/log/build.sha256
