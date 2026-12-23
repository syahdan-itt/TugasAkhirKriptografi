// Demo A/B tanpa secret: halaman hanya membaca payload dan mengubah nilainya.
// Penandatanganan terjadi di generator lokal; verifikasi hanya terjadi di server.
"use strict";

function b64urlDecode(text) {
  const padded = text.replace(/-/g, "+").replace(/_/g, "/") + "=".repeat((4 - (text.length % 4)) % 4);
  const bytes = Uint8Array.from(atob(padded), (c) => c.charCodeAt(0));
  return new TextDecoder().decode(bytes);
}

function b64urlEncode(text) {
  const bytes = new TextEncoder().encode(text);
  let binary = "";
  bytes.forEach((b) => (binary += String.fromCharCode(b)));
  return btoa(binary).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
}

// Hanya membaca (Base64URL), TIDAK membuktikan keutuhan data.
function readPayload(token) {
  const parts = token.trim().split(".");
  if (parts.length !== 3) throw new Error("Token harus berformat header.payload.signature");
  return JSON.parse(b64urlDecode(parts[1]));
}

// Mengganti payload tetapi mempertahankan header dan signature asli.
function tamperToken(token, changes) {
  const [header, , signature] = token.trim().split(".");
  const payload = { ...readPayload(token), ...changes };
  return `${header}.${b64urlEncode(JSON.stringify(payload))}.${signature}`;
}

async function send(baseUrl, route, body) {
  const response = await fetch(baseUrl + route, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  let json = null;
  try { json = await response.json(); } catch (_) { /* body bukan JSON */ }
  return { status: response.status, json };
}

async function runDemo(baseUrl, token, newAmount) {
  const original = readPayload(token);
  const changed = { ...original, amount: newAmount };
  const tampered = tamperToken(token, { amount: newAmount });
  return {
    original,
    changed,
    a: {
      original: { request: original, ...(await send(baseUrl, "/transaction-without-jwt", original)) },
      changed: { request: changed, ...(await send(baseUrl, "/transaction-without-jwt", changed)) },
    },
    b: {
      original: { request: { transaction: token.trim() }, ...(await send(baseUrl, "/transaction", { transaction: token.trim() })) },
      changed: { request: { transaction: tampered }, ...(await send(baseUrl, "/transaction", { transaction: tampered })) },
    },
  };
}

if (typeof module !== "undefined") module.exports = { readPayload, tamperToken, runDemo };
