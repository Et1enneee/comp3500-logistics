#!/usr/bin/env node
// Summarise a user-test session file. Usage: node summarise.mjs sessions.csv
import fs from "node:fs";

const file = process.argv[2] ?? "docs/user-test/sessions.csv";
const rows = fs.readFileSync(file, "utf8").trim().split(/\r?\n/).slice(1)
  .filter(Boolean)
  .map((line) => {
    const [participant, task, attempt, start, end, outcome, ...rest] = line.split(",");
    const seconds = (Date.parse(end) - Date.parse(start)) / 1000;
    return { participant, task, attempt: Number(attempt), seconds, outcome, notes: rest.join(",") };
  });

if (!rows.length) {
  console.error("No session rows. Fill sessions.csv from a real session first.");
  process.exit(1);
}

const tasks = [...new Set(rows.map((r) => r.task))].sort();
const median = (xs) => {
  const s = [...xs].sort((a, b) => a - b);
  const m = Math.floor(s.length / 2);
  return s.length % 2 ? s[m] : (s[m - 1] + s[m]) / 2;
};

const table = tasks.map((t) => {
  const rs = rows.filter((r) => r.task === t);
  const ok = rs.filter((r) => r.outcome === "success").length;
  return { task: t, attempts: rs.length, success: ok, median: Math.round(median(rs.map((r) => r.seconds))) };
});
const success = rows.filter((r) => r.outcome === "success").length;
const overall = Math.round(median(rows.map((r) => r.seconds)));

console.log("| Task | Attempts | Success | Median s |");
console.log("|---|---|---|---|");
for (const r of table) console.log(`| ${r.task} | ${r.attempts} | ${r.success} | ${r.median} |`);
console.log(`\nSuccess ${success}/${rows.length} (${Math.round((100 * success) / rows.length)}%); median ${overall} s.`);
console.log("\nPaste into logistics/evidence/user-validation.md:\n");
console.log(`> ${success}/${rows.length} attempts succeeded across ${tasks.length} tasks; median ${overall} s per attempt.`);
