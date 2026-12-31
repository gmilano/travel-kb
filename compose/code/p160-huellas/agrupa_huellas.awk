# pasada 160 - cota 160-P1. CERO RED. Una sola pasada por fichero.
# Clave: el slug que esta EN LA PROPIA FILA de la huella (leccion 89-G2 de retail).
# Sin clases de corchetes con multibyte (160-D1).
{
  line = $0
  nh = 0; delete hs
  tmp = line
  while (match(tmp, /`[0-9a-f][0-9a-f][0-9a-f][0-9a-f][0-9a-f][0-9a-f][0-9a-f][0-9a-f][0-9a-f][0-9a-f][0-9a-f][0-9a-f]`/)) {
    h = substr(tmp, RSTART+1, 12); hs[++nh] = h
    tmp = substr(tmp, RSTART+RLENGTH)
  }
  if (nh == 0) next
  ns = 0; delete ss
  tmp = line
  while (match(tmp, /github\.com\/[A-Za-z0-9._-]+\/[A-Za-z0-9._-]+/)) {
    s = substr(tmp, RSTART+11, RLENGTH-11); sub(/\.$/, "", s); ss[++ns] = s
    tmp = substr(tmp, RSTART+RLENGTH)
  }
  if (ns == 0) {
    tmp = line
    while (match(tmp, /`[A-Za-z0-9._-]+\/[A-Za-z0-9._-]+`/)) {
      s = substr(tmp, RSTART+1, RLENGTH-2); ss[++ns] = s
      tmp = substr(tmp, RSTART+RLENGTH)
    }
  }
  if (ns == 0) next
  for (i=1;i<=nh;i++) for (j=1;j<=ns;j++) print hs[i] "\t" ss[j] "\t" FILENAME
}
