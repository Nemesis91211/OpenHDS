#!/usr/bin/env bash
set -euo pipefail

# CI 只需要 Ubuntu 自带的软件源，避免预装的第三方源故障影响测试。
source_file=/etc/apt/sources.list.d/ubuntu.sources
if [[ ! -s "$source_file" ]]; then
    source_file=/etc/apt/sources.list
fi
test -s "$source_file"
opts=(-o "Dir::Etc::sourcelist=$source_file" -o Dir::Etc::sourceparts=- -o Acquire::Retries=3)
sudo apt-get "${opts[@]}" update
sudo apt-get "${opts[@]}" install -y --no-install-recommends "$@"
