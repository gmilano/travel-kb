#!/usr/bin/env bash
# 171-P3 step 1: (slug, recorded licence) from table rows. The licence cell is the one whose
# text STARTS with a recognised SPDX family token; prose and parentheticals are trimmed off.
set -u
for f in agents/top.md repos/foundations.md verticals/solutions.md; do
  awk -F'|' -v F="$f" '
    /^\|/ && /github\.com\// {
      slug=""; lic="";
      for(i=1;i<=NF;i++){
        c=$i; gsub(/^[ \t*`]+|[ \t*`]+$/,"",c);
        if(slug=="" && match(c,/github\.com\/[^ )\/]+\/[^ )\/]+/)){
          s=substr(c,RSTART+11,RLENGTH-11); gsub(/[),.`]+$/,"",s); slug=s; continue }
        if(lic=="" && c ~ /^(MIT|Apache-2\.0|BSD-2-Clause|BSD-3-Clause|ISC|MPL-2\.0|AGPL-3\.0|GPL-3\.0|GPL-2\.0|LGPL-3\.0|LGPL-2\.1|OSL-3\.0|AFL-3\.0|UPL-1\.0|EPL-2\.0|Unlicense|CC0-1\.0)/){
          match(c,/^[A-Za-z0-9.\-]+/); lic=substr(c,RSTART,RLENGTH) }
      }
      if(slug!="" && lic!="") printf "%s\t%s\t%s\n", slug, lic, F
    }' "$f"
done
