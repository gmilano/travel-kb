#!/usr/bin/env bash
# 171-P2 step 1: every TABLE ROW that carries BOTH a github slug AND a bare absolute date
# in its own cell.  The date must be the WHOLE cell (a date inside prose is not a push column).
set -u
for f in agents/top.md repos/foundations.md verticals/solutions.md; do
  awk -F'|' -v F="$f" '
    /^\|/ && /github\.com\// {
      slug=""; fecha="";
      for(i=1;i<=NF;i++){
        c=$i; gsub(/^[ \t]+|[ \t]+$/,"",c);
        if(slug=="" && match(c,/github\.com\/[^ )\/]+\/[^ )\/]+/)){
          s=substr(c,RSTART+11,RLENGTH-11); gsub(/[),.]+$/,"",s); slug=s }
        if(c ~ /^\*{0,2}[0-9]{4}-[0-9]{2}-[0-9]{2}\*{0,2}$/){ gsub(/\*/,"",c); fecha=c }
      }
      if(slug!="" && fecha!="") printf "%s\t%s\t%s\n", slug, fecha, F
    }' "$f"
done
