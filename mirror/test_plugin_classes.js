#!/usr/bin/env node
/* Plugin class-layer test (JS) — the LuHm-OS library pattern.
 *
 * Canon describes the LuHm-OS JavaScript library's plugin system as a
 * plugin CLASS + VARIABLE system: plugins are classes registered on
 * the library, and a class declares its variables (the manifest
 * fields) once. This test proves the class layer in plugin_system.js
 * behaves that way WITHOUT moving the wire:
 *
 *   1. all six registry manifests register as plugin classes;
 *   2. a class instance encodes the identical wire as the plain
 *      wire-core functions (byte-identity vs Python is the cross
 *      test's job — test_cross_impl.py);
 *   3. declared variables are exactly the manifest fields, and a
 *      construction override merges over them;
 *   4. instance overrides never mutate the class's declared variables;
 *   5. the class layer fails closed (bad variables, non-class
 *      registration, unknown id).
 *
 * Run:  node test_plugin_classes.js     (exit 0 = all pass)
 */
"use strict";

var fs = require("node:fs");
var path = require("node:path");
var assert = require("node:assert");
var ps = require("./plugin_system.js");

var HERE = __dirname;
var FAILURES = [];

function check(label, fn) {
  try {
    fn();
    console.log("PASS  " + label);
  } catch (e) {
    FAILURES.push(label);
    console.log("FAIL  " + label + ": " + e.message);
  }
}

var IDS = ["dice-3d", "task-list", "task-list-mini", "mirror-stream",
           "generation-dispatcher", "readback-sidecar"];
var MANIFESTS = {};
IDS.forEach(function (id) {
  MANIFESTS[id] = JSON.parse(fs.readFileSync(
    path.join(HERE, "plugins", id + ".plugin.json"), "utf8"));
});

var registry = new ps.LuhmPluginRegistry();

check("all six registry manifests register as plugin classes", function () {
  IDS.forEach(function (id) { registry.fromManifest(MANIFESTS[id]); });
  assert.deepStrictEqual(registry.list(), IDS.slice().sort());
  assert.strictEqual(registry.get("dice-3d").pluginClass, "Dice3dPlugin");
  assert.strictEqual(registry.get("readback-sidecar").pluginClass,
                     "ReadbackSidecarPlugin");
});

check("class instance encodes the identical wire as the plain functions",
  function () {
    var inst = registry.create("dice-3d");
    assert.strictEqual(inst.encode(), ps.encodePlugin(MANIFESTS["dice-3d"]));
    assert.deepStrictEqual(inst.toManifest(), MANIFESTS["dice-3d"]);
    assert.strictEqual(inst.digest(), MANIFESTS["dice-3d"].sha256);
  });

check("declared variables are the manifest fields; overrides merge over them",
  function () {
    var fields = Object.keys(MANIFESTS["task-list"]).filter(function (k) {
      return k !== "schema" && k !== "sha256";
    }).sort();
    assert.deepStrictEqual(ps.LuhmPlugin.VARIABLES.slice().sort(), fields);
    var inst = registry.create("task-list", { version: "1.1.0" });
    assert.strictEqual(inst.get("version"), "1.1.0");
    assert.strictEqual(inst.toManifest().version, "1.1.0");
    ps.validatePluginManifest(inst.toManifest());
  });

check("instance overrides never mutate the class variables", function () {
  var again = registry.create("task-list");
  assert.strictEqual(again.get("version"), "1.0.0");
  assert.deepStrictEqual(again.toManifest(), MANIFESTS["task-list"]);
});

check("the class layer fails closed", function () {
  var vars = {};
  ps.LuhmPlugin.VARIABLES.forEach(function (k) {
    vars[k] = MANIFESTS["task-list"][k];
  });
  vars.kind = "nope";
  assert.throws(function () { ps.LuhmPlugin.define(vars); }, ps.PluginError);
  assert.throws(function () { registry.register(function () {}); },
                ps.PluginError);
  assert.throws(function () { registry.create("no-such-plugin"); },
                ps.PluginError);
});

console.log();
if (FAILURES.length) {
  console.log("PLUGIN CLASS TEST (JS): FAIL (" + FAILURES.length + " failing)");
  process.exit(1);
}
console.log("PLUGIN CLASS TEST (JS): PASS (5/5)");
