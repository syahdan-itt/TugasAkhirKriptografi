#!/usr/bin/env bash
# Menjalankan protokol benchmark A/B (lihat benchmark/PROTOKOL.md).
# Prasyarat: Docker. Secret dibuat acak per eksekusi dan tidak ditulis ke berkas.
#   REPEATS=3 LOADS="10 50 100" DURATION=60s WARMUP=10s PAUSE=5 bash benchmark/run-ab.sh
set -euo pipefail
cd "$(dirname "$0")/.."

REPEATS=${REPEATS:-3}; LOADS=${LOADS:-"10 50 100"}; DURATION=${DURATION:-60s}
WARMUP=${WARMUP:-10s}; PAUSE=${PAUSE:-5}
OUT=${OUT:-benchmark/results/raw.jsonl}
NET=jeson-net; SERVER=jeson-bench; IMAGE=jeson-bench
SECRET=$(python -c "import secrets; print(secrets.token_hex(32))")

docker build -q -t "$IMAGE" . >/dev/null
docker network create "$NET" >/dev/null 2>&1 || true
docker rm -f "$SERVER" >/dev/null 2>&1 || true
docker run -d --name "$SERVER" --network "$NET" -e JWT_SECRET="$SECRET" \
  -e TRANSACTION_MODE=benchmark "$IMAGE" >/dev/null
trap 'docker rm -f "$SERVER" >/dev/null 2>&1 || true' EXIT
sleep 6

k6run() { # target vus duration
  MSYS_NO_PATHCONV=1 docker run --rm -i --network "$NET" \
    -e TARGET="$1" -e VUS="$2" -e DURATION="$3" \
    -e BASE_URL="http://$SERVER:8000" -e JWT_SECRET="$SECRET" \
    grafana/k6 run --quiet - < test_transaction.js | grep '^HASIL ' | sed 's/^HASIL //'
}

echo "pemanasan $WARMUP per jalur (dibuang)"
for t in a b; do k6run "$t" 10 "$WARMUP" >/dev/null; done

: > "$OUT"
seq=0
for vus in $LOADS; do
  for r in $(seq 1 "$REPEATS"); do
    if (( r % 2 == 1 )); then order="a b"; else order="b a"; fi
    for t in $order; do
      seq=$((seq + 1))
      line=$(k6run "$t" "$vus" "$DURATION")
      echo "${line/\{/\{\"seq\":$seq,\"repeat\":$r,}" >> "$OUT"
      echo "seq=$seq vus=$vus repeat=$r target=$t selesai"
      sleep "$PAUSE"
    done
  done
done
echo "selesai: $OUT"
