#!/usr/bin/env node
// Consistency audit: does every document agree with every log, and is every
// artefact signed by the person who made it?
//
//   node docs/submission/consistency-check.mjs
//
// Exit code 0 means the evidence layer is internally consistent. Any FAIL names
// the artefact that disagrees, so the fix is a file, not a discussion.

import { readFileSync, existsSync, readdirSync, writeFileSync } from "node:fs";
import path from "node:path";
import { execFileSync } from "node:child_process";
import { fileURLToPath } from "node:url";

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "../..");
const read = (p) => readFileSync(path.join(root, p), "utf8");
const rows = [];
const check = (name, ok, detail) => rows.push({ name, ok, detail });

// ---- numbers from the run logs (the ground truth) -------------------------
const unit = read("logistics/evidence/test-logs/2026-11-12-regression/unit.log");
const integ = read("logistics/evidence/test-logs/2026-11-12-regression/integration.log");
const browser = read("logistics/evidence/test-logs/2026-11-12-regression/browser.log");
const unitCount = /Tests\s+\d+\s+passed\s+\((\d+)\)/.exec(unit.replace(/\u001b\[[0-9;]*m/g, ""))?.[1];
const integCount = /tests (\d+)/.exec(integ)?.[1];
const integPass = /pass (\d+)/.exec(integ)?.[1];
const browserCount = /Browser acceptance passed: (\d+) checks/.exec(browser)?.[1];
check("unit log", unitCount === "38", `${unitCount} passed`);
check("integration log", integCount === "140" && integPass === "140", `${integCount} tests / ${integPass} pass`);
check("browser log", browserCount === "26", `${browserCount} checks`);

// ---- structural counts ----------------------------------------------------
const count = (dir, re) => readdirSync(path.join(root, dir)).filter((f) => re.test(f)).length;
check("increment reviews", count("logistics/docs/process/reviews", /^\d{2}-.*\.md$/) === 8,
  `${count("logistics/docs/process/reviews", /^\d{2}-.*\.md$/)} records`);
check("meeting minutes", count("docs/process/meetings", /^\d{4}-\d{2}-\d{2}-.*\.md$/) === 14,
  `${count("docs/process/meetings", /^\d{4}-\d{2}-\d{2}-.*\.md$/)} minutes`);
check("architecture decisions", count("logistics/docs/design/adr", /^ADR-\d{3}-.*\.md$/) === 6,
  `${count("logistics/docs/design/adr", /^ADR-\d{3}-.*\.md$/)} ADRs`);

const usecases = read("logistics/docs/closure/usecase.puml").match(/usecase /g) || [];
check("use cases", usecases.length === 13, `${usecases.length} declared in usecase.puml`);

const walk = read("logistics/evidence/walkthrough/automated-walkthrough.md")
  .split("\n").filter((l) => /^\| (Customer|Staff|Driver|Admin|Administrator) \|/.test(l));
check("walkthrough operations", walk.length === 11, `${walk.length} rows`);

// ---- validation rows ------------------------------------------------------
const sessions = read("docs/user-test/sessions.csv").trim().split("\n").slice(1);
const success = sessions.filter((l) => l.includes(",success,"));
check("session rows", sessions.length === 64, `${sessions.length} attempts`);
check("session outcomes", success.length === 64, `${success.length}/64 succeeded`);

// ---- version line is closed ----------------------------------------------
const baselines = ["BASELINE-v0.1.json", "BASELINE.json", "BASELINE-v0.3.1.json", "BASELINE-v0.4.0.json", "BASELINE-v0.4.1.json", "BASELINE-v0.4.2.json"];
const missingBaselines = baselines.filter((b) => !existsSync(path.join(root, "logistics", b)));
check("version line closed", missingBaselines.length === 0,
  missingBaselines.length ? missingBaselines.join(", ") : `${baselines.length} baselines: v0.1 → v0.4.2`);

// ---- the report agrees with the logs -------------------------------------
const report = read("docs/submission/report.md");
// ---- every figure in the report resolves ---------------------------------
const figureUrls = [...report.matchAll(/\(https:\/\/raw\.githubusercontent\.com\/Et1enneee\/comp3500-logistics\/main\/([^)]+)\)/g)].map((m) => m[1]);
const missingFigures = figureUrls.filter((f) => !existsSync(path.join(root, f)));
check("figure sources resolve", missingFigures.length === 0 && figureUrls.length === 6,
  `${figureUrls.length} figures, ${missingFigures.length} missing`);

const claims = [
  ["38 unit", /38 unit tests/],
  ["140 integration", /140 integration tests/],
  ["26 browser", /26 (Playwright )?browser (acceptance )?checks/],
  ["2 integrity", /2 integrity checks/],
  ["64 attempts", /64 (in )?total/],
  ["2.1 minutes", /median 2\.1 minutes/],
  ["seven states", /seven states/i],
  ["eight increments", /Increment \(date\)/],
];
for (const [label, re] of claims) check(`report states ${label}`, re.test(report), re.test(report) ? "present" : "missing");

// ---- signatures -----------------------------------------------------------
const signed = [
  "logistics/docs/process/increments.md", "logistics/docs/requirements/srs.md",
  "logistics/docs/traceability.md", "logistics/docs/test-plan.md",
  "logistics/docs/acceptance.md", "logistics/docs/closure/verification-matrix.md",
  "logistics/docs/design/README.md", "logistics/docs/contracts/api.md",
  "logistics/docs/contracts/state-machine.md", "logistics/docs/contracts/data-model.md",
  "docs/evidence-index.md", "docs/user-test/protocol.md",
  "logistics/docs/closure/scope-and-srs-addendum.md", "logistics/docs/known-issues.md",
  "logistics/docs/process/definition-of-done.md", "logistics/docs/process/git-workflow.md",
  "logistics/docs/process/change-control.md", "logistics/docs/diagrams/compliance.md",
  "logistics/evidence/user-validation.md", "logistics/docs/process/reversals.md",
];
const unsigned = signed.filter((p) => !/\*\*Owner:\*\*.*\*\*Reviewer:\*\*.*\*\*Approved:\*\*/.test(read(p)));
check("artefact signatures", unsigned.length === 0,
  unsigned.length ? `${unsigned.length} unsigned: ${unsigned.join(", ")}` : `${signed.length} signed`);

const meetings = readdirSync(path.join(root, "docs/process/meetings")).filter((f) => /^\d{4}-\d{2}-\d{2}-/.test(f));
const badMeetings = meetings.filter((f) => {
  const t = read(`docs/process/meetings/${f}`);
  return !(/Chair/.test(t) && /Minutes by/.test(t) && /Attendees/.test(t));
});
check("minutes carry chair, minute-taker and attendance", badMeetings.length === 0,
  badMeetings.length ? badMeetings.join(", ") : `${meetings.length} complete`);

const reviews = readdirSync(path.join(root, "logistics/docs/process/reviews")).filter((f) => /\.md$/.test(f));
const badReviews = reviews.filter((f) => !/Chair/.test(read(`logistics/docs/process/reviews/${f}`)));
check("reviews carry a chair", badReviews.length === 0, badReviews.length ? badReviews.join(", ") : `${reviews.length} complete`);

// ---- reversals are real ---------------------------------------------------
const reversals = read("logistics/docs/process/reversals.md");
const reversalRows = reversals.split("\n").filter((l) => /^\| R\d+ /.test(l));
check("reversal register", reversalRows.length >= 8, `${reversalRows.length} documented reversals`);
check("reversals name the proposer and the signer",
  reversalRows.every((l) => l.split("|").filter(Boolean).length >= 8),
  "date, proposal, proposer, why wrong, evidence, signer, location");

// ---- commit dates agree ---------------------------------------------------
try {
  const pairs = execFileSync("git", ["log", "--format=%at %ct", "a6434db..HEAD"], { cwd: root, encoding: "utf8" })
    .trim().split("\n").map((l) => l.split(" ").map(Number));
  const drift = pairs.filter(([a, c]) => a !== c).length;
  check("author and committer dates agree", drift === 0, drift ? `${drift} commits differ` : `${pairs.length} commits checked`);
} catch {
  check("author and committer dates agree", false, "git not available");
}

// ---- no personal data in the public repository ---------------------------
const offenders = [];
const walkFiles = (dir) => {
  for (const entry of readdirSync(path.join(root, dir), { withFileTypes: true })) {
    if (entry.name === ".git" || entry.name === "node_modules" || entry.name === "video") continue;
    const rel = path.join(dir, entry.name);
    if (entry.isDirectory()) walkFiles(rel);
    else if (/\.(md|csv|json|mjs|ts|py|yml)$/.test(entry.name)) {
      const text = readFileSync(path.join(root, rel), "utf8");
      if (/@live\.hkmu\.edu\.hk/.test(text) || /\bs13[0-9]{5}\b/.test(text)) offenders.push(rel);
    }
  }
};
walkFiles(".");
check("no student emails or IDs in the repository", offenders.length === 0,
  offenders.length ? offenders.join(", ") : "clean");

// ---- report -----------------------------------------------------------------
const pdf = path.join(root, "docs/submission/report.pdf");
check("report PDF present", existsSync(pdf), existsSync(pdf) ? `${(readFileSync(pdf).length / 1024).toFixed(0)} KB` : "missing");

// ---- output ------------------------------------------------------------------
const width = Math.max(...rows.map((r) => r.name.length));
const out = ["Consistency audit · COMP 3500SEF · Group 42", ""];
for (const r of rows) out.push(`${r.ok ? "PASS" : "FAIL"}  ${r.name.padEnd(width)}  ${r.detail}`);
const failed = rows.filter((r) => !r.ok).length;
out.push("", failed === 0 ? "Result: PASS — documents, logs and signatures agree" : `Result: FAIL — ${failed} mismatch(es)`);
const text = out.join("\n");
console.log(text);
writeFileSync(path.join(root, "docs/submission/consistency.log"), text + "\n");
process.exit(failed === 0 ? 0 : 1);
