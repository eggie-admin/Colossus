/* Batsu storage adapter.
 *
 * One tiny interface so every Batsu widget face persists state the same
 * way no matter where it is hosted:
 *
 *   var store = BatsuStorage.create('batsu-state', defaults);
 *   var state = store.get();        // object (defaults on first run)
 *   store.set(nextState);           // replace + persist
 *   store.update(fn);               // fn(state) -> mutate, then persist
 *
 * Backends, picked automatically:
 *   1. Muse widget bridge  (window.hatchWidget.getState/setState)
 *   2. localStorage         (plain WebView / browser)
 *   3. in-memory            (last resort; state lives for the page only)
 *
 * No external requests. WebView-friendly.
 */
(function (global) {
  'use strict';

  function clone(obj) {
    return JSON.parse(JSON.stringify(obj));
  }

  function hatchBackend() {
    var hw = global.hatchWidget;
    if (!hw || typeof hw.getState !== 'function' || typeof hw.setState !== 'function') return null;
    return {
      name: 'hatch',
      load: function (key, defaults) {
        var s = hw.getState(clone(defaults));
        return (s && typeof s === 'object') ? s : clone(defaults);
      },
      save: function (key, state) { hw.setState(state); }
    };
  }

  function localBackend() {
    try {
      var probe = '__batsu_probe__';
      global.localStorage.setItem(probe, '1');
      global.localStorage.removeItem(probe);
    } catch (e) { return null; }
    return {
      name: 'localStorage',
      load: function (key, defaults) {
        try {
          var raw = global.localStorage.getItem(key);
          return raw ? JSON.parse(raw) : clone(defaults);
        } catch (e) { return clone(defaults); }
      },
      save: function (key, state) {
        try { global.localStorage.setItem(key, JSON.stringify(state)); } catch (e) {}
      }
    };
  }

  function memoryBackend() {
    var mem = {};
    return {
      name: 'memory',
      load: function (key, defaults) {
        return (key in mem) ? clone(mem[key]) : clone(defaults);
      },
      save: function (key, state) { mem[key] = clone(state); }
    };
  }

  function create(key, defaults) {
    var backend = hatchBackend() || localBackend() || memoryBackend();
    var state = backend.load(key, defaults);
    return {
      backend: backend.name,
      get: function () { return state; },
      set: function (next) { state = next; backend.save(key, state); },
      update: function (fn) { fn(state); backend.save(key, state); }
    };
  }

  global.BatsuStorage = { create: create };
})(typeof window !== 'undefined' ? window : this);
