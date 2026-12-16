#!/bin/bash

set -eu
# shellcheck source=tests/scripts/config.source
. "$(dirname "$(dirname "$(realpath "$0")")")"/config.source

pulp debug has-plugin --name "container" || exit 23

cleanup() {
  pulp container remote destroy --name "cli_test_container_remote" || true
}
trap cleanup EXIT

cleanup

expect_succ pulp container remote list

expect_succ pulp container remote create --name "cli_test_container_remote" --upstream-name "hello" --url "$FILE_REMOTE_URL"
if pulp debug has-plugin --name "container" --specifier ">=2.28.0"
then
  expect_succ pulp container remote update --remote "cli_test_container_remote" \
    --includes '["latest", "v*"]' --excludes '["v*-rc*"]'
fi
expect_succ pulp container remote list
expect_succ pulp container remote destroy --remote "cli_test_container_remote"
