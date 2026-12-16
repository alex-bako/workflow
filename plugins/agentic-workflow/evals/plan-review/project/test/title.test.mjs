import { test } from "node:test";
import assert from "node:assert/strict";
import { createTitle } from "../src/title.mjs";

test("typing changes the title and marks it unsaved", () => {
  const field = createTitle("Draft", async () => {});
  field.type("Plan");
  assert.equal(field.title, "Plan");
  assert.equal(field.status, "unsaved");
});

test("commit saves the current title", async () => {
  const saved = [];
  const field = createTitle("Draft", async text => { saved.push(text); });
  field.type("Plan");
  await field.commit();
  assert.deepEqual(saved, ["Plan"]);
  assert.equal(field.status, "saved");
});
