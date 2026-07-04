/* ============================================================
   ROJEX Labs Technologies — Main JavaScript
   Shared across all pages + page-specific initialisation
   ============================================================ */

'use strict';

/* ---------- LOADER ---------- */
window.addEventListener('load', () => {
  setTimeout(() => {
    const loader = document.getElementById('loader');
    if (!loader) return;
    loader.classList.add('out');
    setTimeout(() => loader.remove(), 700);
  }, 1400);
});


/* ---------- NAVIGATION SCROLL ---------- */
(function initNav() {
  const nav = document.getElementById('nav');
  if (!nav) return;
  window.addEventListener('scroll', () => {
    nav.classList.toggle('scrolled', window.scrollY > 40);
  });
})();

/* ---------- MOBILE MENU ---------- */
(function initMobileMenu() {
  const btn   = document.getElementById('menu-btn');
  const menu  = document.getElementById('mmenu');
  if (!btn || !menu) return;

  let open = false;
  btn.addEventListener('click', () => {
    open = !open;
    menu.classList.toggle('open', open);
    btn.textContent = open ? '✕' : '☰';
  });

  menu.querySelectorAll('a').forEach(a => {
    a.addEventListener('click', () => {
      open = false;
      menu.classList.remove('open');
      btn.textContent = '☰';
    });
  });
})();

/* ---------- DARK / LIGHT THEME ---------- */
(function initTheme() {
  const btn = document.getElementById('theme-btn');
  if (!btn) return;

  const STORAGE_KEY = 'rojex-theme';

  function applyTheme(dark) {
    document.body.classList.toggle('light', !dark);
    btn.textContent = dark ? '🌙' : '☀️';
    document.querySelectorAll('[data-logo]').forEach(img => {
      img.src = dark ? img.dataset.logoDark : img.dataset.logoLight;
    });
  }

  // Restore saved preference; default to dark
  let dark = localStorage.getItem(STORAGE_KEY) !== 'light';
  applyTheme(dark);

  btn.addEventListener('click', () => {
    dark = !dark;
    localStorage.setItem(STORAGE_KEY, dark ? 'dark' : 'light');
    applyTheme(dark);
  });
})();

/* ---------- SCROLL REVEAL ---------- */
(function initReveal() {
  const obs = new IntersectionObserver(entries => {
    entries.forEach(e => {
      if (e.isIntersecting) {
        e.target.classList.add('vis');
        obs.unobserve(e.target);
      }
    });
  }, { threshold: 0.1, rootMargin: '0px 0px -40px 0px' });

  document.querySelectorAll('.rv, .rv-l, .rv-r, .rv-s').forEach(el => obs.observe(el));
})();

/* ---------- ANIMATED COUNTERS ---------- */
(function initCounters() {
  const obs = new IntersectionObserver(entries => {
    entries.forEach(e => {
      if (!e.isIntersecting) return;
      const el     = e.target;
      const target = parseInt(el.dataset.target, 10);
      const suffix = el.dataset.suffix || '';
      let current  = 0;
      const step   = target / 60;
      const id = setInterval(() => {
        current = Math.min(current + step, target);
        el.textContent = Math.floor(current) + suffix;
        if (current >= target) clearInterval(id);
      }, 25);
      obs.unobserve(el);
    });
  }, { threshold: 0.5 });

  document.querySelectorAll('.counter').forEach(el => obs.observe(el));
})();

/* ---------- FAQ ACCORDION ---------- */
function toggleFaq(el) {
  const answer = el.nextElementSibling;
  const isOpen = answer.classList.contains('open');

  // Close all
  document.querySelectorAll('.faq-a.open').forEach(a => {
    a.classList.remove('open');
    a.previousElementSibling.classList.remove('active');
  });

  // Open clicked if it was closed
  if (!isOpen) {
    answer.classList.add('open');
    el.classList.add('active');
  }
}

/* ---------- PORTFOLIO FILTER (home only) ---------- */
(function initPortfolioFilter() {
  const btns = document.querySelectorAll('.fil-btn');
  const grid = document.getElementById('portfolio-grid');
  if (!btns.length || !grid) return;

  btns.forEach(btn => {
    btn.addEventListener('click', () => {
      btns.forEach(b => b.classList.remove('active'));
      btn.classList.add('active');
      const filter = btn.dataset.filter;
      grid.querySelectorAll('[data-cat]').forEach(item => {
        const show = filter === 'all' || item.dataset.cat === filter;
        item.style.display = show ? '' : 'none';
      });
    });
  });
})();

/* ---------- CONTACT FORM ---------- */
(function initContactForm() {
  const form = document.getElementById('contact-form');
  if (!form) return;

  form.addEventListener('submit', e => {
    e.preventDefault();
    const btn     = document.getElementById('submit-btn');
    const success = document.getElementById('form-success');
    btn.textContent = 'Sending…';
    btn.disabled = true;
    setTimeout(() => {
      if (success) success.style.display = 'block';
      form.reset();
      btn.textContent = 'Send Message →';
      btn.disabled = false;
    }, 1200);
  });
})();

/* ---------- NEWSLETTER ---------- */
function handleNewsletter(e) {
  e.preventDefault();
  e.target.innerHTML = '<p style="color:var(--green);font-size:14px;font-weight:600;">✓ Subscribed! Thank you.</p>';
}

/* ---------- SMOOTH SCROLL FOR ANCHOR LINKS ---------- */
document.querySelectorAll('a[href^="#"]').forEach(a => {
  a.addEventListener('click', e => {
    const target = document.querySelector(a.getAttribute('href'));
    if (target) { e.preventDefault(); target.scrollIntoView({ behavior: 'smooth', block: 'start' }); }
  });
});

/* ---------- HERO PARTICLE CANVAS (home only — pure 2D, guaranteed full coverage) ---------- */
(function initHero() {
  const canvas = document.getElementById('hero-canvas');
  if (!canvas) return;

  const ctx = canvas.getContext('2d');
  const DPR = Math.min(window.devicePixelRatio || 1, 2);
  let W = 0, H = 0, stars = [];
  let mouseX = 0, mouseY = 0, targetMX = 0, targetMY = 0;

  /* Palette: blue, green, white-blue */
  const PALETTE = [
    [37,  99,  235],
    [0,   200, 150],
    [180, 215, 255],
  ];

  /* ---- SIZE & STAR GENERATION ---- */
  function setup() {
    const hero = canvas.parentElement;
    W = (hero && hero.offsetWidth)  || window.innerWidth;
    H = (hero && hero.offsetHeight) || window.innerHeight;

    canvas.width  = Math.round(W * DPR);
    canvas.height = Math.round(H * DPR);
    canvas.style.width  = W + 'px';
    canvas.style.height = H + 'px';
    ctx.setTransform(DPR, 0, 0, DPR, 0, 0);

    /* density: ~1 star per 4 500 px², clamped 200–320 */
    const count = Math.max(200, Math.min(Math.round((W * H) / 4500), 320));

    stars = Array.from({ length: count }, () => {
      const type = Math.random() < 0.5 ? 0 : Math.random() < 0.65 ? 1 : 2;
      return {
        x:     Math.random() * W,        // placed across the FULL canvas width
        y:     Math.random() * H,        // placed across the FULL canvas height
        r:     Math.random() * 1.5 + 0.5,
        vx:    (Math.random() - 0.5) * 0.1,
        vy:    (Math.random() - 0.5) * 0.1,
        phase: Math.random() * Math.PI * 2,
        base:  Math.random() * 0.4 + 0.35,
        type,
        /* parallax depth layer: closer stars shift more with mouse */
        depth: Math.random() * 0.5 + 0.05,
      };
    });
  }

  setup();
  window.addEventListener('resize', setup);

  document.addEventListener('mousemove', e => {
    targetMX = (e.clientX / window.innerWidth  - 0.5) * 18;
    targetMY = (e.clientY / window.innerHeight - 0.5) * 12;
  });

  /* ---- ANIMATION LOOP ---- */
  let t = 0;
  function draw() {
    requestAnimationFrame(draw);
    t += 0.006;

    /* smooth mouse lag */
    mouseX += (targetMX - mouseX) * 0.06;
    mouseY += (targetMY - mouseY) * 0.06;

    ctx.clearRect(0, 0, W, H);

    /* move stars & wrap at edges so coverage never drops */
    stars.forEach(s => {
      s.x += s.vx;
      s.y += s.vy;
      if (s.x < -6)  s.x = W + 6;
      if (s.x > W+6) s.x = -6;
      if (s.y < -6)  s.y = H + 6;
      if (s.y > H+6) s.y = -6;
    });

    /* ---- connection lines between nearby stars ---- */
    const LINE_DIST = Math.min(W, H) * 0.14;   // ~140 px on 1080p, scales on mobile
    ctx.lineWidth = 0.5;
    for (let i = 0; i < stars.length; i++) {
      const ax = stars[i].x + mouseX * stars[i].depth;
      const ay = stars[i].y + mouseY * stars[i].depth;
      for (let j = i + 1; j < stars.length; j++) {
        const bx = stars[j].x + mouseX * stars[j].depth;
        const by = stars[j].y + mouseY * stars[j].depth;
        const d  = Math.hypot(ax - bx, ay - by);
        if (d < LINE_DIST) {
          ctx.beginPath();
          ctx.moveTo(ax, ay);
          ctx.lineTo(bx, by);
          ctx.strokeStyle = `rgba(37,99,235,${(1 - d / LINE_DIST) * 0.13})`;
          ctx.stroke();
        }
      }
    }

    /* ---- draw each star ---- */
    stars.forEach(s => {
      const pulse = 0.78 + 0.22 * Math.sin(t * 1.4 + s.phase);
      const op    = s.base * pulse;
      const sx    = s.x + mouseX * s.depth;
      const sy    = s.y + mouseY * s.depth;
      const [r, g, b] = PALETTE[s.type];

      /* soft glow halo */
      const g2 = ctx.createRadialGradient(sx, sy, 0, sx, sy, s.r * 6);
      g2.addColorStop(0, `rgba(${r},${g},${b},${(op * 0.3).toFixed(3)})`);
      g2.addColorStop(1, `rgba(${r},${g},${b},0)`);
      ctx.beginPath();
      ctx.arc(sx, sy, s.r * 6, 0, Math.PI * 2);
      ctx.fillStyle = g2;
      ctx.fill();

      /* sharp core */
      ctx.beginPath();
      ctx.arc(sx, sy, s.r, 0, Math.PI * 2);
      ctx.fillStyle = `rgba(${r},${g},${b},${Math.min(op * 1.5, 1).toFixed(3)})`;
      ctx.fill();
    });
  }

  draw();
})();
