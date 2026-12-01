/*
 * contact.js, contact form validation and mailto hand-off.
 * Nothing is sent to or stored on a server: a valid form opens the visitor's
 * own email app. All values are URL-encoded; nothing is inserted as HTML.
 */
(function () {
  'use strict';

  var RECIPIENT = 'n_mukhambet@kbtu.kz';
  var FIELDS = ['name', 'email', 'message'];
  var EMAIL_PATTERN = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  var MAX_LENGTH = { name: 100, email: 254, message: 2000 };

  function t(key) {
    return window.I18n ? window.I18n.t(key) : '';
  }

  // Returns the error key for a field, or '' when the value is valid.
  function errorFor(field, value) {
    if (!value) return 'contact.errors.' + field;
    if (field === 'email' && !EMAIL_PATTERN.test(value)) return 'contact.errors.email';
    if (value.length > MAX_LENGTH[field]) return 'contact.errors.tooLong';
    return '';
  }

  function showResult(field, errorKey) {
    var input = document.getElementById(field);
    var message = document.getElementById(field + '-error');
    message.setAttribute('data-error-key', errorKey);
    message.textContent = errorKey ? t(errorKey) : '';
    if (errorKey) {
      input.setAttribute('aria-invalid', 'true');
      input.setAttribute('aria-describedby', field + '-error');
    } else {
      input.removeAttribute('aria-invalid');
      input.removeAttribute('aria-describedby');
    }
  }

  function validate(field) {
    var value = document.getElementById(field).value.trim();
    var errorKey = errorFor(field, value);
    showResult(field, errorKey);
    return errorKey === '';
  }

  document.addEventListener('DOMContentLoaded', function () {
    var form = document.getElementById('contact-form');
    if (!form) return;
    var status = document.getElementById('form-status');

    // Re-check a field while the visitor fixes it.
    FIELDS.forEach(function (field) {
      document.getElementById(field).addEventListener('input', function () {
        if (this.hasAttribute('aria-invalid')) validate(field);
      });
    });

    form.addEventListener('submit', function (event) {
      event.preventDefault();

      // Validate every field (map, not every(), so all errors are shown at once).
      var results = FIELDS.map(validate);
      var firstInvalid = FIELDS[results.indexOf(false)];
      if (firstInvalid) {
        status.removeAttribute('data-status-key');
        status.textContent = '';
        // Focus moves to the first problem; its error is read via aria-describedby.
        document.getElementById(firstInvalid).focus();
        return;
      }

      var name = document.getElementById('name').value.trim();
      var email = document.getElementById('email').value.trim();
      var message = document.getElementById('message').value.trim();
      var subject = encodeURIComponent(t('contact.mailSubject') + ' ' + name);
      var body = encodeURIComponent(message + '\n\n' + t('contact.mailFrom') + ' ' + name + ' (' + email + ')');

      status.setAttribute('data-status-key', 'contact.success');
      status.textContent = t('contact.success');
      window.location.href = 'mailto:' + RECIPIENT + '?subject=' + subject + '&body=' + body;
    });

    // Translate visible messages when the language changes.
    document.addEventListener('languagechange', function () {
      FIELDS.forEach(function (field) {
        var message = document.getElementById(field + '-error');
        var key = message.getAttribute('data-error-key');
        if (key) message.textContent = t(key);
      });
      var statusKey = status.getAttribute('data-status-key');
      if (statusKey) status.textContent = t(statusKey);
    });
  });
})();
