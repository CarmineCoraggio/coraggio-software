const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

const read = name => fs.readFileSync(path.join(__dirname, '..', name), 'utf8');
const scripts = ['theme.js', 'app.js'].map(read);
const storage = new Map();

function loadPage(systemDark, blocked = false) {
  let pressed;
  let click;
  let change;
  const button = {
    hidden: true,
    setAttribute(name, value) { if (name === 'aria-pressed') pressed = value; },
    addEventListener(name, handler) { if (name === 'click') click = handler; }
  };
  const media = {
    matches: systemDark,
    addEventListener(name, handler) { if (name === 'change') change = handler; }
  };
  const documentElement = { dataset: {} };
  const context = vm.createContext({
    document: { documentElement, querySelector: () => button },
    matchMedia: () => media,
    localStorage: {
      getItem(key) {
        if (blocked) throw new Error('Storage blocked');
        return storage.get(key);
      },
      setItem(key, value) {
        if (blocked) throw new Error('Storage blocked');
        storage.set(key, value);
      }
    }
  });
  for (const script of scripts) vm.runInContext(script, context);
  assert.equal(button.hidden, false);
  return {
    pressed: () => pressed,
    changeSystem(matches) { media.matches = matches; change(); },
    click
  };
}

const initial = loadPage(false);
assert.equal(initial.pressed(), 'false');
initial.changeSystem(true);
assert.equal(initial.pressed(), 'true');
initial.click();
assert.equal(storage.get('coraggio-theme'), 'light');
assert.equal(loadPage(true).pressed(), 'false');
loadPage(false).click();
assert.equal(storage.get('coraggio-theme'), 'dark');
assert.equal(loadPage(false).pressed(), 'true');
const blocked = loadPage(true, true);
blocked.click();
assert.equal(blocked.pressed(), 'false');
console.log('Checked system theme, toggling, persistence and blocked storage');
