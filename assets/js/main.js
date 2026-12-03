/* Aibyn — shared script (vanilla ES6, no dependencies) */
(function () {
  'use strict';

  var LANG_KEY = 'lang';

  /* ---------- 1. Language chooser redirect ---------- */

  function initChooserRedirect() {
    var body = document.body;
    if (!body || !body.dataset.chooser) return;

    var saved = null;
    try {
      saved = window.localStorage.getItem(LANG_KEY);
    } catch (err) {
      saved = null;
    }

    var params = new URLSearchParams(window.location.search);
    if (saved && saved !== 'choose' && !params.has('choose')) {
      window.location.replace('/' + saved + '/');
    }
  }

  /* ---------- 2. Chooser buttons: remember the choice ---------- */

  function initChooserButtons() {
    var buttons = document.querySelectorAll('[data-lang-link]');
    Array.prototype.forEach.call(buttons, function (link) {
      link.addEventListener('click', function () {
        try {
          window.localStorage.setItem(LANG_KEY, link.dataset.langLink);
        } catch (err) {
          /* storage unavailable — the plain href still works */
        }
      });
    });
  }

  /* ---------- 3. Language switcher: keep the hash, update storage ---------- */

  function initLangSwitcher() {
    var links = document.querySelectorAll('.lang-switch__link[data-lang]');
    if (!links.length) return;

    function applyHash() {
      var hash = window.location.hash || '';
      Array.prototype.forEach.call(links, function (link) {
        link.setAttribute('href', link.dataset.base + hash);
      });
    }

    applyHash();
    window.addEventListener('hashchange', applyHash);

    Array.prototype.forEach.call(links, function (link) {
      link.addEventListener('click', function () {
        try {
          window.localStorage.setItem(LANG_KEY, link.dataset.lang);
        } catch (err) {
          /* ignore */
        }
        /* the href (already carrying the hash) navigates normally */
      });
    });
  }

  /* ---------- 4. Burger menu ---------- */

  function initBurger() {
    var burger = document.querySelector('.burger');
    var nav = document.getElementById('site-nav');
    if (!burger || !nav) return;

    function setOpen(open) {
      burger.setAttribute('aria-expanded', open ? 'true' : 'false');
      nav.classList.toggle('is-open', open);
    }

    burger.addEventListener('click', function () {
      setOpen(burger.getAttribute('aria-expanded') !== 'true');
    });

    nav.addEventListener('click', function (event) {
      if (event.target.closest('a')) setOpen(false);
    });

    document.addEventListener('keydown', function (event) {
      if (event.key === 'Escape' && burger.getAttribute('aria-expanded') === 'true') {
        setOpen(false);
        burger.focus();
      }
    });
  }

  /* ---------- 5. Active section highlighting ---------- */

  function initScrollSpy() {
    var links = Array.prototype.filter.call(
      document.querySelectorAll('.site-nav__link[href*="#"]'),
      function (link) {
        return link.hostname === window.location.hostname &&
          link.pathname === window.location.pathname;
      }
    );
    if (!links.length || !('IntersectionObserver' in window)) return;

    var map = {};
    links.forEach(function (link) {
      var id = link.getAttribute('href').split('#')[1];
      if (id) map[id] = link;
    });

    var observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        links.forEach(function (link) {
          link.classList.remove('is-active');
          link.removeAttribute('aria-current');
        });
        var active = map[entry.target.id];
        if (active) {
          active.classList.add('is-active');
          active.setAttribute('aria-current', 'true');
        }
      });
    }, { rootMargin: '-45% 0px -50% 0px' });

    Object.keys(map).forEach(function (id) {
      var section = document.getElementById(id);
      if (section) observer.observe(section);
    });
  }

  /* ---------- 6. Scroll reveal ---------- */

  function initReveal() {
    var items = document.querySelectorAll('.reveal');
    if (!items.length) return;

    if (!('IntersectionObserver' in window)) {
      Array.prototype.forEach.call(items, function (item) {
        item.classList.add('is-visible');
      });
      return;
    }

    var observer = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add('is-visible');
          observer.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12 });

    Array.prototype.forEach.call(items, function (item) {
      observer.observe(item);
    });
  }

  /* ---------- 7. Back to top ---------- */

  function initToTop() {
    var button = document.querySelector('.to-top');
    if (!button) return;

    function update() {
      button.classList.toggle('is-visible', window.scrollY > 480);
    }

    window.addEventListener('scroll', update, { passive: true });
    update();

    button.addEventListener('click', function () {
      window.scrollTo({ top: 0, behavior: 'smooth' });
    });
  }

  /* ---------- 8. Contact form ---------- */

  function initForm() {
    var form = document.querySelector('.js-contact-form');
    if (!form) return;

    var i18n = {
      kk: {
        name: 'Атыңызды жазыңыз.',
        emailRequired: 'Электрондық поштаңызды жазыңыз.',
        emailInvalid: 'Электрондық пошта мекенжайы дұрыс емес.',
        messageRequired: 'Хабарламаңызды жазыңыз.',
        messageLength: 'Хабарлама 10–2000 таңбадан тұруы керек.',
        fail: 'Хабарламаны жіберу мүмкін болмады. Әрекетті кейінірек қайталаңыз немесе LinkedIn арқылы жазыңыз.',
        success: 'Рахмет! Хабарламаңыз жіберілді.'
      },
      ru: {
        name: 'Укажите ваше имя.',
        emailRequired: 'Укажите ваш e-mail.',
        emailInvalid: 'Некорректный e-mail адрес.',
        messageRequired: 'Введите сообщение.',
        messageLength: 'Сообщение должно содержать от 10 до 2000 символов.',
        fail: 'Не удалось отправить сообщение. Попробуйте позже или напишите мне в LinkedIn.',
        success: 'Спасибо! Ваше сообщение отправлено.'
      },
      en: {
        name: 'Please enter your name.',
        emailRequired: 'Please enter your e-mail.',
        emailInvalid: 'Please enter a valid e-mail address.',
        messageRequired: 'Please enter a message.',
        messageLength: 'The message must be 10–2000 characters long.',
        fail: 'The message could not be sent. Please try again later or contact me on LinkedIn.',
        success: 'Thank you! Your message has been sent.'
      }
    };

    var lang = document.documentElement.lang || 'en';
    var t = i18n[lang] || i18n.en;

    var fields = {
      name: form.querySelector('#contact-name'),
      email: form.querySelector('#contact-email'),
      message: form.querySelector('#contact-message')
    };

    function setError(input, key, message) {
      var errorBox = form.querySelector('#' + key + '-error');
      if (!input || !errorBox) return;
      if (message) {
        input.setAttribute('aria-invalid', 'true');
        errorBox.textContent = message;
        errorBox.classList.add('is-visible');
      } else {
        input.removeAttribute('aria-invalid');
        errorBox.textContent = '';
        errorBox.classList.remove('is-visible');
      }
    }

    function validate() {
      var ok = true;
      var firstBad = null;

      function fail(input, key, message) {
        setError(input, key, message);
        ok = false;
        if (!firstBad) firstBad = input;
      }

      if (!fields.name.value.trim()) {
        fail(fields.name, 'name', t.name);
      } else {
        setError(fields.name, 'name', null);
      }

      var email = fields.email.value.trim();
      if (!email) {
        fail(fields.email, 'email', t.emailRequired);
      } else if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)) {
        fail(fields.email, 'email', t.emailInvalid);
      } else {
        setError(fields.email, 'email', null);
      }

      var message = fields.message.value.trim();
      if (!message) {
        fail(fields.message, 'message', t.messageRequired);
      } else if (message.length < 10 || message.length > 2000) {
        fail(fields.message, 'message', t.messageLength);
      } else {
        setError(fields.message, 'message', null);
      }

      if (firstBad) firstBad.focus();
      return ok;
    }

    form.setAttribute('novalidate', 'novalidate');
    form.addEventListener('submit', function (event) {
      event.preventDefault();
      var status = form.querySelector('.form__status');
      status.textContent = '';
      status.classList.remove('is-error', 'is-success');

      if (!validate()) return;

      var honeypot = form.querySelector('#contact-website');
      if (honeypot && honeypot.value) return;

      var submitButton = form.querySelector('button[type="submit"]');
      if (submitButton) submitButton.disabled = true;

      fetch('/contact.php', {
        method: 'POST',
        body: new FormData(form)
      })
        .then(function (response) {
          if (!response.ok) throw new Error('HTTP ' + response.status);
          status.textContent = t.success;
          status.classList.add('is-success');
          form.reset();
        })
        .catch(function () {
          status.textContent = t.fail;
          status.classList.add('is-error');
        })
        .finally(function () {
          if (submitButton) submitButton.disabled = false;
        });
    });
  }

  /* ---------- boot ---------- */

  function init() {
    initChooserRedirect();
    initChooserButtons();
    initLangSwitcher();
    initBurger();
    initScrollSpy();
    initReveal();
    initToTop();
    initForm();
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
