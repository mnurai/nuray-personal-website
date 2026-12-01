/*
 * i18n.js — language engine (Kazakh / Russian / English).
 *
 * Content lives in js/i18n/{kk,ru,en}.js as window.I18N.<lang> = { nested keys }.
 * Elements opt in with:
 *   data-i18n="section.key"              -> textContent
 *   data-i18n-attr="attr:key attr2:key2" -> attributes (aria-label, alt, …)
 * Text is always inserted with textContent / setAttribute, never innerHTML.
 *
 * Language resolution order: ?lang= → localStorage → browser language → English.
 */
(function () {
  'use strict';

  var SUPPORTED = ['kk', 'ru', 'en'];
  var FALLBACK = 'en';
  var STORAGE_KEY = 'lang';
  var current = FALLBACK;

  // localStorage can throw (private mode, blocked storage) — never let it break the page.
  function readStored() {
    try {
      return window.localStorage.getItem(STORAGE_KEY);
    } catch (e) {
      return null;
    }
  }

  function saveStored(lang) {
    try {
      window.localStorage.setItem(STORAGE_KEY, lang);
    } catch (e) {
      /* storage unavailable: the choice simply is not remembered */
    }
  }

  function isSupported(lang) {
    return SUPPORTED.indexOf(lang) !== -1;
  }

  function resolveLanguage() {
    var query = new URLSearchParams(window.location.search).get('lang');
    if (isSupported(query)) return query;

    var stored = readStored();
    if (isSupported(stored)) return stored;

    var browser = (navigator.language || '').slice(0, 2).toLowerCase();
    if (isSupported(browser)) return browser;

    return FALLBACK;
  }

  // Look up "a.b.c" in one dictionary.
  function lookup(lang, key) {
    var dict = (window.I18N || {})[lang];
    return key.split('.').reduce(function (node, part) {
      return node && typeof node === 'object' ? node[part] : undefined;
    }, dict);
  }

  // Translate a key in the current language; fall back to English, then to ''.
  function t(key) {
    var text = lookup(current, key);
    if (typeof text === 'string') return text;
    var fallback = lookup(FALLBACK, key);
    if (typeof fallback === 'string') {
      console.warn('[i18n] missing "' + key + '" in ' + current + ', using English');
      return fallback;
    }
    console.warn('[i18n] unknown key "' + key + '"');
    return '';
  }

  function render() {
    var page = document.body.getAttribute('data-page');

    document.documentElement.lang = current;

    // Page title and meta description.
    var title = t('pages.' + page + '.title');
    if (title) document.title = title;
    var meta = document.querySelector('meta[name="description"]');
    var description = t('pages.' + page + '.description');
    if (meta && description) meta.setAttribute('content', description);

    // Text content.
    document.querySelectorAll('[data-i18n]').forEach(function (el) {
      var text = t(el.getAttribute('data-i18n'));
      if (text) el.textContent = text;
    });

    // Attributes.
    document.querySelectorAll('[data-i18n-attr]').forEach(function (el) {
      el.getAttribute('data-i18n-attr').split(/\s+/).forEach(function (pair) {
        var parts = pair.split(':');
        var text = parts.length === 2 ? t(parts[1]) : '';
        if (text) el.setAttribute(parts[0], text);
      });
    });

    // Language buttons show which language is active.
    document.querySelectorAll('[data-lang]').forEach(function (button) {
      button.setAttribute('aria-pressed', String(button.getAttribute('data-lang') === current));
    });
  }

  function setLanguage(lang) {
    if (!isSupported(lang)) return;
    current = lang;
    saveStored(lang);
    render();
    // Let other scripts (contact form, menu) re-translate their dynamic text.
    document.dispatchEvent(new CustomEvent('languagechange', { detail: { lang: lang } }));
  }

  function init() {
    current = resolveLanguage();
    saveStored(current);
    render();

    // A shared link with ?lang= has done its job: keep the address bar clean.
    if (new URLSearchParams(window.location.search).has('lang') && window.history.replaceState) {
      var url = new URL(window.location.href);
      url.searchParams.delete('lang');
      window.history.replaceState(null, '', url.pathname + url.search + url.hash);
    }

    // Switch in place: no reload, the visitor stays on the same page and position.
    document.querySelectorAll('[data-lang]').forEach(function (button) {
      button.addEventListener('click', function () {
        setLanguage(button.getAttribute('data-lang'));
      });
    });
  }

  window.I18n = {
    t: t,
    setLanguage: setLanguage,
    current: function () { return current; }
  };

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
