#!/usr/bin/env bash
# Is the discriminator POSITION rather than COUNT?  A genuinely archived project says so
# ONCE, in the header.  A README that DOCUMENTS deprecation says it many times, deep in the body.
set -u
VOC='\bis now archived\b|\bno longer maintained\b|\bunmaintained\b|\bnot maintained\b|\bdeprecated\b|\bread.only\b|\babandoned\b|\bdiscontinued\b|\barchived\b'
printf 'slug\tn\toffset_primera\tlongitud\tpct\tclase\n'
while IFS=$'\t' read -r slug r n t clase; do
  [ -z "${slug:-}" ] && continue
  b=$(curl -s "https://raw.githubusercontent.com/$slug/$r/README.md" | tr '\n' ' ')
  len=$(printf '%s' "$b" | wc -c)
  off=$(printf '%s' "$b" | grep -obiE "$VOC" | head -1 | cut -d: -f1)
  [ -z "$off" ] && off=-1
  pct=$(awk -v o="$off" -v l="$len" 'BEGIN{if(l>0&&o>=0)printf "%.1f", 100*o/l; else print "-"}')
  printf '%s\t%s\t%s\t%s\t%s\t%s\n' "$slug" "$n" "$off" "$len" "$pct" "$clase"
done < entrada_pos.tsv
