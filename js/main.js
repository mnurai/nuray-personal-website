/*
 * main.js — mobile menu, active navigation link, reveal animation, footer year.
 * Plain ES2017 (no optional chaining) so older mobile browsers can parse it.
 */
(function () {
  'use strict';

  function t(key) {
    return window.I18n ? window.I18n.t(key) : '';
  }

  // Highlight the current page in the navigation.
  function markActiveLink() {
    var page = document.body.getAttribute('data-page');
    var link = document.querySelector('[data-page-link="' + page + '"]');
    if (link) link.setAttribute('aria-current', 'page');
  }

  // Mobile menu: button toggles, Escape and link clicks close it.
  function initMenu() {
    var button = document.querySelector('.menu-button');
    var nav = document.querySelector('.site-nav');
    if (!button || !nav) return;

    function setOpen(open) {
      nav.classList.toggle('open', open);
      button.setAttribute('aria-expanded', String(open));
      button.setAttribute('aria-label', t(open ? 'nav.close' : 'nav.menu') || (open ? 'Close menu' : 'Open menu'));
    }

    button.addEventListener('click', function () {
      setOpen(!nav.classList.contains('open'));
    });

    nav.querySelectorAll('a').forEach(function (link) {
      link.addEventListener('click', function () {
        setOpen(false);
      });
    });

    document.addEventListener('keydown', function (event) {
      if (event.key === 'Escape' && nav.classList.contains('open')) {
        setOpen(false);
        button.focus();
      }
    });

    // Keep the button label in the new language.
    document.addEventListener('languagechange', function () {
      setOpen(nav.classList.contains('open'));
    });
  }

  // Fade sections in when they scroll into view. Without IntersectionObserver
  // (old browsers) everything is shown immediately so content is never hidden.
  function initReveal() {
    var items = document.querySelectorAll('.reveal');
    if (!('IntersectionObserver' in window)) {
      items.forEach(function (el) { el.classList.add('visible'); });
      return;
    }
    var observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add('visible');
          observer.unobserve(entry.target);
        }
      });
    }, { threshold: 0.1 });
    items.forEach(function (el) { observer.observe(el); });
  }

  function setYear() {
    var year = document.querySelector('[data-year]');
    if (year) year.textContent = String(new Date().getFullYear());
  }

  document.addEventListener('DOMContentLoaded', function () {
    markActiveLink();
    initMenu();
    initReveal();
    setYear();
  });
})();
