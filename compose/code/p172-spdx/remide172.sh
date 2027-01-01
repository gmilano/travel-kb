#!/usr/bin/env bash
# Re-measure pushed_at / archived / stars. The API error object is NEITHER empty NOR "null",
# so its SHAPE is checked before any value is read (lessons 89-D8 and 171-D1: never let an
# error vote). Prints ERROR:<code> rather than a plausible number.
set -u
for slug in "$@"; do
  o=$(gh api -X GET search/repositories -f q="repo:$slug" 2>&1)
  if ! echo "$o" | jq -e '.items' >/dev/null 2>&1; then
    printf '%s\tERROR\t%s\n' "$slug" "$(echo "$o" | head -1 | cut -c1-90)"; continue
  fi
  n=$(echo "$o" | jq '.items | length')
  if [ "$n" = "0" ]; then printf '%s\tNO_INDEX\t-\t-\t-\n' "$slug"; continue; fi
  echo "$o" | jq -r --arg s "$slug" '.items[0] | [$s,"OK",(.pushed_at|split("T")[0]),(.stargazers_count|tostring),(.archived|tostring),(.license.spdx_id//"null"),.full_name] | @tsv'
done
