/* =====================================================================
   HOMEPAGE ANNOUNCEMENT CARD (the "lightbox")
   ---------------------------------------------------------------------
   TO UPDATE: edit the ANNOUNCEMENT values below and change `id`
   (any new value) so returning visitors see the new message once.
   TO TURN OFF: set `enabled: false`.
   `link` can be a page (e.g. "news/" or a blog post folder like
   "gii-costa-rica-facility/") or "#loc-heredia" to open the Costa Rica
   location panel on the homepage.
   ===================================================================== */
var ANNOUNCEMENT = {
  enabled:  true,
  id:       'costa-rica-2026-12',
  eyebrow:  'Now in Costa Rica',
  title:    'Gii Heredia, Costa Rica',
  text:     'Engineering and cable & connector production in the Americas — a TAA-compliant, strategic alternative to Asia manufacturing.',
  linkText: 'Learn more',
  link:     '#loc-heredia',
  delayMs:  1200     // shown once the visitor scrolls past the hero, after this delay
};

(function () {
  var A = ANNOUNCEMENT;
  if (!A || !A.enabled) return;
  var KEY = 'gii-announcement-dismissed';
  try { if (localStorage.getItem(KEY) === A.id) return; } catch (e) {}

  var css = document.createElement('style');
  css.textContent =
    '.gii-announce{position:fixed;left:24px;bottom:24px;z-index:900;max-width:340px;background:#fff;border-radius:12px;' +
    'box-shadow:0 18px 44px rgba(14,61,46,.22);border-top:4px solid #8BC342;padding:18px 20px 16px;font-family:inherit;' +
    'opacity:0;transform:translateY(12px);transition:opacity .35s ease,transform .35s ease}' +
    '.gii-announce.is-in{opacity:1;transform:none}' +
    '.gii-announce-eyebrow{display:block;font-size:11px;font-weight:700;letter-spacing:.1em;text-transform:uppercase;color:#346c2b;margin-bottom:4px}' +
    '.gii-announce-title{font-family:Barlow,sans-serif;font-weight:800;font-size:1.1rem;color:#122E18;margin:0 24px 6px 0;line-height:1.25}' +
    '.gii-announce-text{font-size:.9rem;color:#444;line-height:1.5;margin:0 0 10px}' +
    '.gii-announce-link{font-weight:700;font-size:.9rem;color:#346c2b;text-decoration:none}' +
    '.gii-announce-link:hover{text-decoration:underline}' +
    '.gii-announce-close{position:absolute;top:8px;right:10px;background:none;border:0;font-size:22px;line-height:1;color:#888;cursor:pointer}' +
    '.gii-announce-close:hover{color:#122E18}' +
    '@media (max-width:600px){.gii-announce{left:12px;right:84px;bottom:16px;max-width:none}}';
  document.head.appendChild(css);

  var box = document.createElement('aside');
  box.className = 'gii-announce';
  box.setAttribute('aria-label', 'Announcement');
  box.innerHTML =
    '<button type="button" class="gii-announce-close" aria-label="Dismiss announcement">&times;</button>' +
    '<span class="gii-announce-eyebrow"></span><p class="gii-announce-title"></p>' +
    '<p class="gii-announce-text"></p><a class="gii-announce-link"></a>';
  box.querySelector('.gii-announce-eyebrow').textContent = A.eyebrow;
  box.querySelector('.gii-announce-title').textContent = A.title;
  box.querySelector('.gii-announce-text').textContent = A.text;
  var link = box.querySelector('.gii-announce-link');
  link.textContent = A.linkText + ' →';
  link.href = A.link;

  function dismiss() {
    try { localStorage.setItem(KEY, A.id); } catch (e) {}
    box.classList.remove('is-in');
    setTimeout(function () { box.remove(); }, 350);
  }
  box.querySelector('.gii-announce-close').addEventListener('click', dismiss);
  link.addEventListener('click', function (e) {
    var m = /^#loc-(.+)$/.exec(A.link);
    if (m) {
      var tab = document.getElementById('loc-tab-' + m[1]);
      if (tab) {
        e.preventDefault();
        tab.scrollIntoView({ behavior: 'smooth', block: 'center' });
        if (tab.getAttribute('aria-selected') !== 'true') tab.click();
      }
    }
    dismiss();
  });

  var shown = false;
  function show() {
    if (shown) return; shown = true;
    window.removeEventListener('scroll', onScroll);
    setTimeout(function () {
      document.body.appendChild(box);
      requestAnimationFrame(function () { requestAnimationFrame(function () { box.classList.add('is-in'); }); });
    }, A.delayMs || 0);
  }
  // Wait until the visitor scrolls past the hero so the card never covers the main call to action
  function onScroll() {
    var hero = document.querySelector('.hero');
    var limit = hero ? hero.offsetHeight * 0.6 : window.innerHeight * 0.6;
    if (window.scrollY > limit) show();
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();
})();
