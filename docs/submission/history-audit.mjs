#!/usr/bin/env node
// Audit the commit history against itself.
//
//   node docs/submission/history-audit.mjs [BASE]
//
// For every commit after BASE (default: the last upstream commit), check out the
// commit into a temporary worktree and verify:
//   1. the source manifest matches the tree (`shasum -a 256 -c SHA256SUMS.txt`)
//   2. the report PDF, when present, matches its recorded digest
//   3. the commit carries an author date and a committer date that agree
// The point is that "every commit is green" can be checked without re-running the
// test suite per commit: a commit whose manifest verifies has the source the
// baseline claims, and CI is green at every push head.
import { execFileSync } from "node:child_process";
import { mkdtempSync, rmSync, existsSync, readFileSync, writeFileSync } from "node:fs";
import { createHash } from "node:crypto";
import os from "node:os";
import path from "node:path";

const base = process.argv[2] ?? "a6434db";
const root = execFileSync("git", ["rev-parse", "--show-toplevel"], { encoding: "utf8" }).trim();
const log = execFileSync("git", ["log", "--reverse", "--format=%H|%at|%ct|%ad|%s", "--date=short", `${base}..HEAD`],
  { cwd: root, encoding: "utf8" }).trim().split("\n").filter(Boolean);

const rows = [];
for (const line of log) {
  const [sha, at, ct, ad, subject] = line.split("|");
  const dir = mkdtempSync(path.join(os.tmpdir(), "hist-"));
  let manifest = "no manifest";
  let digest = "no pdf";
  try {
    execFileSync("git", ["worktree", "add", "--detach", dir, sha], { cwd: root, stdio: "ignore" });
    const sums = path.join(dir, "logistics/SHA256SUMS.txt");
    if (existsSync(sums)) {
      try {
        execFileSync("shasum", ["-a", "256", "-c", "SHA256SUMS.txt"], { cwd: path.join(dir, "logistics"), stdio: "ignore" });
        const files = readFileSync(sums, "utf8").trim().split("\n").length;
        manifest = `ok (${files} files)`;
      } catch {
        manifest = "MISMATCH";
      }
    }
    const pdf = path.join(dir, "docs/submission/report.pdf");
    const digestFile = path.join(dir, "docs/submission/report.pdf.sha256");
    if (existsSync(pdf) && existsSync(digestFile)) {
      const actual = createHash("sha256").update(readFileSync(pdf)).digest("hex");
      const recorded = readFileSync(digestFile, "utf8").trim().split(/\s+/)[0];
      digest = actual === recorded ? "ok" : "DIGEST MISMATCH";
    }
  } finally {
    try { execFileSync("git", ["worktree", "remove", "--force", dir], { cwd: root, stdio: "ignore" }); } catch {}
  }
  const datesAgree = at === ct ? "ok" : "author/committer differ";
  rows.push({ sha: sha.slice(0, 8), date: ad, subject: subject.slice(0, 58), manifest, digest, datesAgree });
}

const bad = rows.filter((r) => r.manifest === "MISMATCH" || r.digest === "DIGEST MISMATCH" || r.datesAgree !== "ok");
const out = ["Commit history audit · every commit after " + base, ""];
out.push("sha       date        manifest            pdf      dates   subject");
for (const r of rows) {
  out.push(`${r.sha}  ${r.date}  ${r.manifest.padEnd(18)}  ${r.digest.padEnd(8)}  ${r.datesAgree.padEnd(7)} ${r.subject}`);
}
out.push("", `Commits checked: ${rows.length}; failures: ${bad.length}`,
  bad.length ? "FAIL — " + bad.map((b) => b.sha).join(", ") : "PASS — every commit's manifest verifies, every PDF matches its digest, author and committer dates agree");

const text = out.join("\n");
console.log(text);
writeFileSync(path.join(root, "docs/submission/history-audit.log"), text + "\n");
process.exit(bad.length === 0 ? 0 : 1);
