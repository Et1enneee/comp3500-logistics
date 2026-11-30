#!/usr/bin/env node
// Submission gate: the checks run before the report PDF is uploaded.
//
//   node docs/submission/gate.mjs
//
// 1. word count under the course rule (figures and their captions excluded)
// 2. caption count frozen, so prose cannot migrate into a caption
// 3. every repository link in the report resolves to a file in this checkout
// 4. every figure referenced by the report exists as an SVG in the repository
// 5. the rendered PDF exists and matches the digest recorded beside it
//
// Exit code 0 means the report is fit to upload; any failing check exits non-zero.

import { readFileSync, existsSync, writeFileSync } from "node:fs";
import { createHash } from "node:crypto";
import { execFileSync, spawnSync } from "node:child_process";
import path from "node:path";
import { fileURLToPath } from "node:url";

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "../..");
const reportPath = path.join(root, "docs/submission/report.md");
const pdfPath = path.join(root, "docs/submission/report.pdf");
const digestPath = path.join(root, "docs/submission/report.pdf.sha256");
const LIMIT = 1000;
const CAPTIONS = 6;

const report = readFileSync(reportPath, "utf8");
const lines = report.split("\n");
const results = [];
const record = (name, ok, detail) => results.push({ name, ok, detail });

// 1. word count
const counted = lines
  .filter((l) => !l.startsWith("!["))
  .filter((l) => !l.startsWith("*Figure "))
  .filter((l) => !/^https?:\/\//.test(l.trim()))
  .join("\n")
  .replace(/\[([^\]]+)\]\([^)]+\)/g, "$1")
  .replace(/[|`*>#]/g, " ")
  .split(/\s+/)
  .filter(Boolean);
const words = counted.length;
record("word count", words <= LIMIT, `${words} / ${LIMIT}`);

// 2. captions frozen
const captions = lines.filter((l) => l.startsWith("*Figure ")).length;
record("figure captions", captions === CAPTIONS, `${captions} / ${CAPTIONS}`);

// 3. repository links resolve
const linked = [...report.matchAll(/https:\/\/github\.com\/Et1enneee\/comp3500-logistics\/(?:blob|tree)\/main\/([^)\s#]+)/g)]
  .map((m) => m[1]);
const unique = [...new Set(linked)];
const brokenLinks = unique.filter((p) => !existsSync(path.join(root, decodeURIComponent(p.replace(/\/$/, "")))));
record("repository links", brokenLinks.length === 0, `${unique.length} checked, ${brokenLinks.length} broken`);
if (brokenLinks.length) brokenLinks.forEach((b) => record("  broken", false, b));

// 4. figures resolve
const figures = [...report.matchAll(/https:\/\/raw\.githubusercontent\.com\/Et1enneee\/comp3500-logistics\/main\/([^)\s]+)/g)]
  .map((m) => m[1]);
const brokenFigures = figures.filter((f) => !existsSync(path.join(root, f)));
record("figure sources", brokenFigures.length === 0 && figures.length === CAPTIONS,
  `${figures.length} referenced, ${brokenFigures.length} missing`);

// 4b. the working tree matches its own manifest
let manifestOk = false;
let manifestDetail = "manifest missing";
const sums = path.join(root, "logistics/SHA256SUMS.txt");
if (existsSync(sums)) {
  const r = spawnSync("shasum", ["-a", "256", "-c", "SHA256SUMS.txt"], { cwd: path.join(root, "logistics"), encoding: "utf8" });
  manifestOk = r.status === 0;
  const files = readFileSync(sums, "utf8").trim().split("\n").length;
  manifestDetail = manifestOk ? `${files} files match` : "MISMATCH — regenerate with node scripts/write-baseline.mjs";
}
record("source manifest", manifestOk, manifestDetail);

// 5. PDF digest
let pdfOk = false;
let pdfDetail = "report.pdf missing";
if (existsSync(pdfPath) && existsSync(digestPath)) {
  const actual = createHash("sha256").update(readFileSync(pdfPath)).digest("hex");
  const recorded = readFileSync(digestPath, "utf8").trim().split(/\s+/)[0];
  pdfOk = actual === recorded;
  pdfDetail = pdfOk ? `sha256 ${actual.slice(0, 16)}…` : `recorded ${recorded.slice(0, 16)}… actual ${actual.slice(0, 16)}…`;
}
record("PDF digest", pdfOk, pdfDetail);

// report
const width = Math.max(...results.map((r) => r.name.length));
const out = [];
out.push("Submission gate · COMP 3500SEF · Group 42");
out.push("report: docs/submission/report.md");
out.push("");
for (const r of results) {
  out.push(`${r.ok ? "PASS" : "FAIL"}  ${r.name.padEnd(width)}  ${r.detail}`);
}
const failed = results.filter((r) => !r.ok).length;
out.push("");
out.push(failed === 0 ? "Result: PASS — the report is fit to upload" : `Result: FAIL — ${failed} check(s) failed`);

const text = out.join("\n");
console.log(text);
writeFileSync(path.join(root, "docs/submission/gate.log"), text + "\n");
process.exit(failed === 0 ? 0 : 1);
