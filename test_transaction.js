// k6: ukur satu jalur per eksekusi terhadap API lokal (mode benchmark).
//   A: POST /transaction-without-jwt   (JSON langsung)
//   B: POST /transaction               ({"transaction": "<JWT HS256>"})
//
// Parameter (environment k6, tanpa nilai bawaan untuk secret):
//   TARGET=a|b  VUS=10  DURATION=60s  BASE_URL=http://localhost:8000
//   JWT_SECRET (hanya untuk B)  SLEEP=0 (detik)  SUMMARY_FILE=hasil.json
//
// Body baru (jti unik, iat/exp segar) dibuat di dalam iterasi tetapi DI LUAR
// permintaan HTTP. `http_req_duration` hanya mencakup permintaan; waktu
// pembuatan/penandatanganan dicatat terpisah pada `token_build_ms`.
import http from 'k6/http';
import { check, sleep } from 'k6';
import { Trend } from 'k6/metrics';
import { hmac } from 'k6/crypto';
import encoding from 'k6/encoding';

const TARGET = (__ENV.TARGET || '').toLowerCase();
const BASE_URL = __ENV.BASE_URL || 'http://localhost:8000';
const AMOUNT = 10000;
const RUN_ID = Date.now().toString(36);
const SUBJECT = 'rekening-k6';

if (TARGET !== 'a' && TARGET !== 'b') {
  throw new Error('Set TARGET=a atau TARGET=b');
}
if (TARGET === 'b' && !__ENV.JWT_SECRET) {
  throw new Error('TARGET=b membutuhkan JWT_SECRET yang sama dengan server');
}

const tokenBuild = new Trend('token_build_ms', true);

export const options = {
  vus: Number(__ENV.VUS || 10),
  duration: __ENV.DURATION || '60s',
  summaryTrendStats: ['avg', 'min', 'med', 'p(95)', 'p(99)', 'max'],
  tags: { target: TARGET.toUpperCase() },
  thresholds: { http_req_failed: ['rate<0.01'] },
};

function payload() {
  const iat = Math.floor(Date.now() / 1000) - 2;
  return {
    sub: SUBJECT,
    jti: `k6-${RUN_ID}-${__VU}-${__ITER}`,
    iat,
    exp: iat + 60,
    amount: AMOUNT,
  };
}

function signHS256(claims) {
  const header = encoding.b64encode(JSON.stringify({ alg: 'HS256', typ: 'JWT' }), 'rawurl');
  const body = encoding.b64encode(JSON.stringify(claims), 'rawurl');
  const signature = hmac('sha256', __ENV.JWT_SECRET, `${header}.${body}`, 'base64rawurl');
  return `${header}.${body}.${signature}`;
}

function build() {
  const start = Date.now();
  const claims = payload();
  const request = TARGET === 'a' ? claims : { transaction: signHS256(claims) };
  tokenBuild.add(Date.now() - start);
  return { claims, request };
}

const ROUTE = TARGET === 'a' ? '/transaction-without-jwt' : '/transaction';

export default function () {
  const { claims, request } = build(); // di luar sampel latensi HTTP
  const res = http.post(BASE_URL + ROUTE, JSON.stringify(request), {
    headers: { 'Content-Type': 'application/json' },
    tags: { name: ROUTE },
  });
  check(res, {
    'status 200': (r) => r.status === 200,
    'diterima dengan jti dan amount sama': (r) => {
      const t = r.json('transaction');
      return r.json('status') === 'accepted' && t && t.jti === claims.jti && t.amount === AMOUNT;
    },
  });
  if (Number(__ENV.SLEEP || 0) > 0) sleep(Number(__ENV.SLEEP));
}

export function handleSummary(data) {
  const d = data.metrics.http_req_duration.values;
  const result = {
    target: TARGET.toUpperCase(),
    vus: options.vus,
    duration: options.duration,
    requests: data.metrics.http_reqs.values.count,
    rps: data.metrics.http_reqs.values.rate,
    avg_ms: d.avg,
    p95_ms: d['p(95)'],
    p99_ms: d['p(99)'],
    error_pct: data.metrics.http_req_failed.values.rate * 100,
    check_fail_pct: (1 - data.metrics.checks.values.rate) * 100,
    token_build_avg_ms: data.metrics.token_build_ms ? data.metrics.token_build_ms.values.avg : 0,
  };
  const line = `HASIL ${JSON.stringify(result)}\n`;
  const outputs = { stdout: line };
  if (__ENV.SUMMARY_FILE) outputs[__ENV.SUMMARY_FILE] = JSON.stringify(result, null, 2);
  return outputs;
}
