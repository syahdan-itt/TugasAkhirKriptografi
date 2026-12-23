// Skenario A/B/C lokal (kartu 017).
// Contoh: k6 run -e SCENARIO=C -e VUS=50 -e DURATION=60s -e JWT_SECRET=... benchmark/k6-bench.js
// BASE_URL, SCENARIO (A|B|C), VUS, DURATION dapat diatur. Secret hanya dari -e, jangan di-commit.
import http from "k6/http";
import crypto from "k6/crypto";
import encoding from "k6/encoding";
import { check } from "k6";

const BASE_URL = __ENV.BASE_URL || "http://localhost:8000";
const SCENARIO = (__ENV.SCENARIO || "A").toUpperCase();
const SECRET = __ENV.JWT_SECRET || "";
const PATHS = { A: "/bench/baseline", B: "/bench/jwt", C: "/bench/jwt-hash" };
const BODY = { sender: "rekening-001", recipient: "rekening-002", amount: 10000 };
// Sama dengan canonical_hash di BenchService: kunci terurut, tanpa spasi.
const CANONICAL = '{"amount":10000,"recipient":"rekening-002","sender":"rekening-001"}';
const REFRESH_MS = 30000; // token transaksi berlaku 60 detik

export const options = {
  scenarios: {
    load: { executor: "constant-vus", vus: Number(__ENV.VUS || 10), duration: __ENV.DURATION || "60s" },
  },
  summaryTrendStats: ["avg", "min", "med", "p(95)", "p(99)", "max"],
  thresholds: { http_req_failed: ["rate<0.01"] },
};

function b64(obj) {
  return encoding.b64encode(JSON.stringify(obj), "rawurl");
}
function sign(payload) {
  const head = b64({ alg: "HS256", typ: "JWT" }) + "." + b64(payload);
  return head + "." + crypto.hmac("sha256", SECRET, head, "base64rawurl");
}
function makeTokens() {
  const now = Math.floor(Date.now() / 1000);
  return {
    at: Date.now(),
    access: sign({ token_type: "access", sub: "k6-user", role: "user", iat: now, exp: now + 900, jti: "k6-a-" + now + "-" + __VU }),
    tx: sign({ token_type: "transaction", tx_hash: crypto.sha256(CANONICAL, "hex"), jti: "k6-t-" + now + "-" + __VU, iat: now, exp: now + 60 }),
  };
}

let cache = null;

export function setup() {
  if (!PATHS[SCENARIO]) throw new Error("SCENARIO harus A, B atau C");
  if (SCENARIO !== "A" && !SECRET) throw new Error("JWT_SECRET wajib untuk B dan C");
}

export default function () {
  const headers = { "Content-Type": "application/json" };
  if (SCENARIO !== "A") {
    // Pembuatan/pembaruan token terjadi di luar request yang diukur.
    if (!cache || Date.now() - cache.at > REFRESH_MS) cache = makeTokens();
    headers.Authorization = "Bearer " + cache.access;
    if (SCENARIO === "C") headers["X-Transaction-Token"] = cache.tx;
  }
  const res = http.post(BASE_URL + PATHS[SCENARIO], JSON.stringify(BODY), {
    headers,
    tags: { scenario: SCENARIO },
  });
  check(res, { "status 200": (r) => r.status === 200, "skenario sesuai": (r) => r.json("scenario") === SCENARIO });
}
