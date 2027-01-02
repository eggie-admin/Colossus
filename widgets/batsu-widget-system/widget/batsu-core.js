/* Batsu Boss Dice — JS rules core. Mirrors ../batsu.py exactly.
 *
 * Canon: d20 punishment game, two-way tally (Lum / Professor, starting
 * 2-2), shared Wrath of the Gods meter — warning at 10 total wrongs,
 * rage at 25. Layer law: workflow layer only, never Lum's soul or
 * personality. A for-fun toy.
 */
(function (global) {
  'use strict';

  var WRATH_WARNING_AT = 10;
  var WRATH_RAGE_AT = 25;

  var LADDER = [
    [20, '15-SECOND VIDEO — anything they want'],
    [17, '~7s LIVE2D piece'],
    [11, 'SHORT LOOP'],
    [5, 'HIS-LIBRARY SHORT PIECE'],
    [2, 'HIS-LIBRARY ANIMATED STILL'],
    [1, '15s HIS-LIBRARY CHAOS']
  ];

  var WRATH_LINES = {
    calm: 'The gods are watching.',
    warning: 'The gods are being angered.',
    rage: 'The gods can no longer control their rage.'
  };

  function rollD20() { return 1 + Math.floor(Math.random() * 20); }

  function rungFor(roll) {
    for (var i = 0; i < LADDER.length; i++) {
      if (roll >= LADDER[i][0]) return LADDER[i][1];
    }
    return LADDER[LADDER.length - 1][1];
  }

  function wrathState(wrath) {
    if (wrath >= WRATH_RAGE_AT) return 'rage';
    if (wrath >= WRATH_WARNING_AT) return 'warning';
    return 'calm';
  }

  function defaultState() {
    return { lum: 2, prof: 2, hist: [] };
  }

  function wrathOf(state) { return state.lum + state.prof; }

  /* Record a wrong for `side` ('lum' | 'professor') on `state`, roll the
   * die, mutate state, and return the result (same shape as batsu.py). */
  function recordWrong(state, side) {
    var before = wrathState(wrathOf(state));
    if (side === 'lum') state.lum++; else state.prof++;
    var roll = rollD20();
    var after = wrathState(wrathOf(state));
    return {
      side: side,
      roll: roll,
      rung: rungFor(roll),
      nat20: roll === 20,
      nat1: roll === 1,
      lum: state.lum,
      prof: state.prof,
      wrath: wrathOf(state),
      wrathState: after,
      wrathLine: WRATH_LINES[after],
      crossed: (after !== before) ? after : null
    };
  }

  global.BatsuCore = {
    WRATH_WARNING_AT: WRATH_WARNING_AT,
    WRATH_RAGE_AT: WRATH_RAGE_AT,
    WRATH_LINES: WRATH_LINES,
    rollD20: rollD20,
    rungFor: rungFor,
    wrathState: wrathState,
    wrathOf: wrathOf,
    defaultState: defaultState,
    recordWrong: recordWrong
  };
})(typeof window !== 'undefined' ? window : this);
