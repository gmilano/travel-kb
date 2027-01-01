#!/usr/bin/env bash
# For each 422 slug, interrogate FOUR independent channels and print them side by side.
set -u
printf 'slug\traw_README\tls_remote_HEAD\tsearch_fork_true\tsearch_commits_rename\n'
for slug in "$@"; do
  raw="-"
  for br in main master; do
    c=$(curl -s -m 20 -o /dev/null -w '%{http_code}' "https://raw.githubusercontent.com/$slug/$br/README.md")
    [ "$c" = "200" ] && { raw="200@$br"; break; }
  done
  h=$(GIT_TERMINAL_PROMPT=0 git ls-remote "https://github.com/$slug" HEAD 2>/dev/null | awk '{print substr($1,1,8)}')
  [ -z "$h" ] && h="SIN_RESPUESTA"
  # does it become findable once FORKS are included?
  fk=$(gh api -X GET search/repositories -f q="repo:$slug fork:true" 2>/dev/null | jq -r '.items[0].full_name // "-"' 2>/dev/null); sleep 2.4
  [ -z "$fk" ] && fk="E422"
  # rename: ask which repo currently holds this HEAD commit
  rn="-"
  if [ "$h" != "SIN_RESPUESTA" ]; then
    full=$(GIT_TERMINAL_PROMPT=0 git ls-remote "https://github.com/$slug" HEAD 2>/dev/null | awk '{print $1}')
    rn=$(gh api -X GET search/commits -f q="hash:$full" 2>/dev/null | jq -r '[.items[].repository.full_name] | unique | join(",") | if .=="" then "-" else . end' 2>/dev/null); sleep 2.4
  fi
  printf '%s\t%s\t%s\t%s\t%s\n' "$slug" "$raw" "$h" "$fk" "${rn:--}"
done
