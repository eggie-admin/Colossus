/* LuHm plugin system — JavaScript counterpart (Node, stdlib only).
 *
 * Mirrors mirror/plugin_system.py: the plugin manifest (schema
 * luhm.plugin/1) with the same strict field set, the same fail-closed
 * validation, the same canonical-JSON + Base64 wire, and the same
 * SHA-256 digest law. A plugin manifest written here is byte-identical
 * in form to one written by the Python module, and each implementation
 * decodes the other's wire — proven by test_cross_impl.py.
 *
 * Manifest SWAPPING (acceptance, SoT authority, downgrade law, audit)
 * is deliberately NOT reimplemented here: acceptance is the Python
 * authority's job, next to the SQL registry. The JS layer declares,
 * encodes, decodes and verifies digests — the widget servlet layer
 * speaks the pass; the node authority decides what loads.
 *
 * Library posture: plain dependency-free module in the LuHm-OS
 * JavaScript library pattern — CommonJS under npm, browser global
 * (`window.LuhmPluginSystem`) under a CDN-style script tag. Shares the
 * canonical/digest helpers with manifest_pass.js when both are loaded;
 * falls back to its own identical copies standalone.
 *
 * Canon alignment (Dec 30, 2026): the library pattern is a plugin
 * CLASS + VARIABLE system, and this module carries that layer below —
 * LuhmPlugin (the base class), LuhmPlugin.define (plugin classes with
 * declared variables), LuhmPluginRegistry (the library's plugin
 * registry). The wire core is unchanged by the class layer: a plugin
 * class instance encodes through encodePlugin, so its wire is
 * byte-identical to the plain-function path (and to Python's).
 *
 * CLI:
 *   node plugin_system.js encode <plugin.json> <wire.txt>
 *   node plugin_system.js decode <wire.txt> <plugin.json>
 *   node plugin_system.js verify <wire.txt>        (prints the digest)
 */
(function (global) {
  "use strict";

  var SCHEMA = "luhm.plugin/1";
  var KINDS = ["widget", "service", "bot", "generation"];
  var FIELDS = ["schema", "id", "name", "seat", "kind", "version",
                "entry_points", "capabilities", "sot", "sha256"];
  var ID_RE = /^[a-z0-9][a-z0-9-]*$/;
  var SEMVER_RE = /^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)$/;
  var SHA256_RE = /^[0-9a-f]{64}$/;
  var HEX_RE = /^[0-9a-f]+$/;
  var REF_SCHEMES = ["git:", "drive:", "vm:", "https:"];
  var ENTRY_KEYS = ["python", "javascript"];

  function PluginError(message) {
    this.name = "PluginError";
    this.message = message;
  }
  PluginError.prototype = Object.create(Error.prototype);

  var pass = (typeof module !== "undefined" && module.exports)
    ? require("./manifest_pass.js")
    : global.LuhmManifestPass;
  var canonical = pass.canonical;

  function sha256Hex(text) {
    var crypto = require("node:crypto");
    return crypto.createHash("sha256").update(text, "utf8").digest("hex");
  }

  function digest(body) {
    return sha256Hex(canonical(body));
  }

  function checkSemver(v) {
    if (typeof v !== "string" || !SEMVER_RE.test(v)) {
      throw new PluginError("version must be semver X.Y.Z, got " + JSON.stringify(v));
    }
  }

  function validatePluginManifest(m) {
    if (m === null || typeof m !== "object" || Array.isArray(m)) {
      throw new PluginError("plugin manifest must be a JSON object");
    }
    var unknown = Object.keys(m).filter(function (k) { return FIELDS.indexOf(k) < 0; });
    if (unknown.length) {
      throw new PluginError("unknown fields reject the manifest: " + unknown.sort().join(", "));
    }
    if (m.schema !== SCHEMA) {
      throw new PluginError("schema must be " + JSON.stringify(SCHEMA));
    }
    if (typeof m.id !== "string" || !ID_RE.test(m.id)) {
      throw new PluginError("id must be a kebab slug (lowercase, digits, hyphens)");
    }
    ["name", "seat"].forEach(function (field) {
      if (typeof m[field] !== "string" || !m[field].trim()) {
        throw new PluginError(field + " must be a non-empty string");
      }
    });
    if (KINDS.indexOf(m.kind) < 0) {
      throw new PluginError("kind must be one of " + KINDS.join(", "));
    }
    checkSemver(m.version);
    var eps = m.entry_points;
    if (eps === null || typeof eps !== "object" || Array.isArray(eps) ||
        Object.keys(eps).length === 0) {
      throw new PluginError("entry_points must be a non-empty object");
    }
    Object.keys(eps).forEach(function (k) {
      if (ENTRY_KEYS.indexOf(k) < 0) {
        throw new PluginError("entry_points keys must be within javascript, python: " + k);
      }
      var ref = eps[k];
      var ok = typeof ref === "string" &&
        REF_SCHEMES.some(function (s) { return ref.indexOf(s) === 0; });
      if (!ok) {
        throw new PluginError("entry_points." + k + " must start with one of " + REF_SCHEMES.join(", "));
      }
    });
    if (!Array.isArray(m.capabilities) || m.capabilities.length === 0 ||
        !m.capabilities.every(function (c) { return typeof c === "string" && c.trim(); })) {
      throw new PluginError("capabilities must be a non-empty list of strings");
    }
    var sot = m.sot;
    if (sot === null || typeof sot !== "object" || Array.isArray(sot) ||
        Object.keys(sot).sort().join(",") !== "ref,sigHex") {
      throw new PluginError("sot must be exactly {ref, sigHex}");
    }
    if (typeof sot.ref !== "string" || !sot.ref) {
      throw new PluginError("sot.ref must be a non-empty string");
    }
    if (typeof sot.sigHex !== "string" || sot.sigHex.length < 64 ||
        sot.sigHex.length % 2 !== 0 || !HEX_RE.test(sot.sigHex)) {
      throw new PluginError("sot: sigHex must be lowercase hex, even length >= 64 chars");
    }
    if (typeof m.sha256 !== "string" || !SHA256_RE.test(m.sha256)) {
      throw new PluginError("sha256 must be 64 lowercase hex");
    }
    var body = {};
    Object.keys(m).forEach(function (k) { if (k !== "sha256") body[k] = m[k]; });
    if (digest(body) !== m.sha256) {
      throw new PluginError("sha256 digest mismatch — plugin manifest was altered");
    }
    return m;
  }

  function buildPluginManifest(fields) {
    var body = {
      schema: SCHEMA,
      id: fields.id,
      name: fields.name,
      seat: fields.seat,
      kind: fields.kind,
      version: fields.version,
      entry_points: fields.entry_points,
      capabilities: fields.capabilities,
      sot: fields.sot,
    };
    var manifest = {};
    Object.keys(body).forEach(function (k) { manifest[k] = body[k]; });
    manifest.sha256 = digest(body);
    return validatePluginManifest(manifest);
  }

  function encodePlugin(manifest) {
    validatePluginManifest(manifest);
    return Buffer.from(canonical(manifest), "utf8").toString("base64");
  }

  function decodePlugin(transport) {
    if (typeof transport !== "string") {
      throw new PluginError("transport must be a Base64 string");
    }
    var obj;
    try {
      var raw = Buffer.from(transport, "base64");
      if (raw.toString("base64").replace(/=+$/, "") !==
          transport.replace(/=+$/, "")) {
        throw new Error("dirty base64");
      }
      obj = JSON.parse(raw.toString("utf8"));
    } catch (e) {
      throw new PluginError("plugin transport does not carry a manifest: " + e.message);
    }
    return validatePluginManifest(obj);
  }

  /* ------------------------------------------------------------------
   * The library plugin-class layer — the LuHm-OS library pattern.
   *
   * In the library, a plugin is a class: LuhmPlugin.define takes the
   * plugin's declared VARIABLES (the manifest fields, minus the
   * computed digest) and returns a plugin class; the registry holds
   * the classes under their plugin ids. An instance is constructed
   * with variable overrides merged over its class's declared
   * variables — the jQuery defaults pattern — and its manifest is
   * built and validated by the wire core above. Declared variables
   * are units: an override replaces a variable whole (entry_points
   * and sot are never deep-merged), and class variables are cloned
   * per instance, never mutated through one.
   * ------------------------------------------------------------------ */

  var VARIABLES = ["id", "name", "seat", "kind", "version",
                   "entry_points", "capabilities", "sot"];

  function cloneValue(v) {
    if (v === null || typeof v !== "object") return v;
    return JSON.parse(JSON.stringify(v));
  }

  function mergeVariables(base, overrides) {
    var out = {};
    [base, overrides].forEach(function (src) {
      if (!src) return;
      Object.keys(src).forEach(function (k) { out[k] = cloneValue(src[k]); });
    });
    return out;
  }

  function classNameFor(id) {
    var parts = String(id).split("-").filter(function (p) { return p; });
    return parts.map(function (p) {
      return p.charAt(0).toUpperCase() + p.slice(1);
    }).join("") + "Plugin";
  }

  function LuhmPlugin(overrides) {
    var declared = (this.constructor && this.constructor.pluginVariables) || {};
    this.variables = mergeVariables(declared, overrides || {});
    this.manifest = buildPluginManifest(this.variables);
  }
  LuhmPlugin.VARIABLES = VARIABLES;
  LuhmPlugin.pluginVariables = {};
  LuhmPlugin.prototype.get = function (name) {
    return this.variables[name];
  };
  LuhmPlugin.prototype.toManifest = function () {
    return this.manifest;
  };
  LuhmPlugin.prototype.digest = function () {
    return this.manifest.sha256;
  };
  LuhmPlugin.prototype.encode = function () {
    return encodePlugin(this.manifest);
  };

  LuhmPlugin.define = function (variables) {
    var declared = mergeVariables({}, variables || {});
    // Fail closed at define time: the declared variables must already
    // build a valid manifest — a class that cannot instantiate is
    // never handed out.
    buildPluginManifest(mergeVariables({}, declared));
    function PluginClass(overrides) {
      LuhmPlugin.call(this, overrides);
    }
    PluginClass.prototype = Object.create(LuhmPlugin.prototype);
    PluginClass.prototype.constructor = PluginClass;
    PluginClass.pluginVariables = declared;
    PluginClass.pluginId = declared.id;
    PluginClass.pluginClass = classNameFor(declared.id);
    return PluginClass;
  };

  function LuhmPluginRegistry() {
    this.classes = {};
  }
  LuhmPluginRegistry.prototype.register = function (klass) {
    if (typeof klass !== "function" ||
        !(klass.prototype instanceof LuhmPlugin) ||
        typeof klass.pluginId !== "string" || !klass.pluginId) {
      throw new PluginError(
        "register expects a plugin class from LuhmPlugin.define");
    }
    this.classes[klass.pluginId] = klass;
    return klass;
  };
  LuhmPluginRegistry.prototype.define = function (variables) {
    return this.register(LuhmPlugin.define(variables));
  };
  LuhmPluginRegistry.prototype.fromManifest = function (manifest) {
    validatePluginManifest(manifest);
    var vars = {};
    VARIABLES.forEach(function (k) { vars[k] = manifest[k]; });
    return this.define(vars);
  };
  LuhmPluginRegistry.prototype.has = function (id) {
    return Object.prototype.hasOwnProperty.call(this.classes, id);
  };
  LuhmPluginRegistry.prototype.get = function (id) {
    if (!this.has(id)) {
      throw new PluginError("no plugin class registered as " + id);
    }
    return this.classes[id];
  };
  LuhmPluginRegistry.prototype.list = function () {
    return Object.keys(this.classes).sort();
  };
  LuhmPluginRegistry.prototype.create = function (id, overrides) {
    var Klass = this.get(id);
    return new Klass(overrides);
  };

  // The library's own plugin registry — the shelf the plugin classes
  // register on, beside the pass on the library namespace.
  var plugins = new LuhmPluginRegistry();

  var api = {
    SCHEMA: SCHEMA,
    KINDS: KINDS,
    PluginError: PluginError,
    buildPluginManifest: buildPluginManifest,
    validatePluginManifest: validatePluginManifest,
    encodePlugin: encodePlugin,
    decodePlugin: decodePlugin,
    VARIABLES: VARIABLES,
    classNameFor: classNameFor,
    LuhmPlugin: LuhmPlugin,
    LuhmPluginRegistry: LuhmPluginRegistry,
    plugins: plugins,
  };

  if (typeof module !== "undefined" && module.exports) module.exports = api;
  global.LuhmPluginSystem = api;

  if (typeof require !== "undefined" && typeof module !== "undefined" &&
      require.main === module) {
    var fs = require("node:fs");
    var cmd = process.argv[2];
    try {
      if (cmd === "encode") {
        var m = JSON.parse(fs.readFileSync(process.argv[3], "utf8"));
        fs.writeFileSync(process.argv[4], encodePlugin(m) + "\n");
      } else if (cmd === "decode") {
        var wire = fs.readFileSync(process.argv[3], "utf8").trim();
        fs.writeFileSync(process.argv[4], JSON.stringify(decodePlugin(wire), null, 2) + "\n");
      } else if (cmd === "verify") {
        var w2 = fs.readFileSync(process.argv[3], "utf8").trim();
        console.log(decodePlugin(w2).sha256);
      } else {
        console.error("usage: encode|decode|verify <in> [out]");
        process.exit(2);
      }
    } catch (e) {
      console.error(e.name + ": " + e.message);
      process.exit(1);
    }
  }
})(typeof window !== "undefined" ? window : globalThis);
