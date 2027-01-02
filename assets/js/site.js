/* ============================================================================
   PORTFOLIO INTERACTIVITY — MOHAMMED THUHIDUL ISLAM SHOVO
   Theme toggle (auto + persisted) · Scroll progress & reveals · Mobile drawer
   Case-study modal · Gallery lightbox · Contact API · Optional D1 hydration
   ============================================================================ */
(function () {
  'use strict';
  document.documentElement.classList.add('js-ready');

  const lang = document.documentElement.getAttribute('lang') || 'en';
  const apiBase = document.body.getAttribute('data-api-base') || '';
  const prefersReduced = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* ---- Theme Management ---- */
  const THEME_KEY = 'shovo-theme';
  function getPreferredTheme() {
    const saved = localStorage.getItem(THEME_KEY);
    if (saved === 'dark' || saved === 'light') return saved;
    return window.matchMedia('(prefers-color-scheme: light)').matches ? 'light' : 'dark';
  }
  function applyTheme(theme) {
    document.documentElement.setAttribute('data-theme', theme);
    document.querySelectorAll('[data-theme-toggle]').forEach(btn => {
      btn.setAttribute('aria-label', theme === 'dark' ? 'Switch to light theme' : 'Switch to dark theme');
      btn.setAttribute('aria-pressed', theme === 'light' ? 'true' : 'false');
      const sun = btn.querySelector('.icon-sun');
      const moon = btn.querySelector('.icon-moon');
      if (sun && moon) {
        sun.style.display = theme === 'dark' ? 'block' : 'none';
        moon.style.display = theme === 'light' ? 'block' : 'none';
      }
    });
  }
  applyTheme(getPreferredTheme());
  document.querySelectorAll('[data-theme-toggle]').forEach(btn => {
    btn.addEventListener('click', () => {
      const next = document.documentElement.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
      localStorage.setItem(THEME_KEY, next);
      applyTheme(next);
    });
  });
  window.matchMedia('(prefers-color-scheme: light)').addEventListener('change', (e) => {
    if (!localStorage.getItem(THEME_KEY)) applyTheme(e.matches ? 'light' : 'dark');
  });

  /* ---- Preserve Scroll Hash When Switching Languages ---- */
  document.querySelectorAll('.lang-btn[href]').forEach(link => {
    link.addEventListener('click', () => {
      if (window.location.hash) {
        link.href = link.getAttribute('href').split('#')[0] + window.location.hash;
      }
    });
  });

  /* ---- Header Scrolled State + Progress Hairline ---- */
  const header = document.querySelector('.site-header');
  const progress = document.querySelector('.scroll-progress');
  function onScroll() {
    const y = window.scrollY || 0;
    if (header) header.classList.toggle('scrolled', y > 24);
    if (progress) {
      const max = Math.max(1, document.documentElement.scrollHeight - window.innerHeight);
      progress.style.transform = `scaleX(${Math.min(1, y / max)})`;
    }
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  /* ---- Mobile Drawer (Accessible: inert + aria-expanded + focus return) ---- */
  const drawer = document.getElementById('mobile-drawer');
  const openBtn = document.querySelector('[data-menu-open]');
  const closeBtn = document.querySelector('[data-menu-close]');
  function setDrawer(open) {
    if (!drawer) return;
    const wasOpen = drawer.classList.contains('open');
    drawer.classList.toggle('open', open);
    drawer.setAttribute('aria-hidden', String(!open));
    if (open) {
      drawer.removeAttribute('inert');
      drawer.inert = false;
    } else {
      drawer.setAttribute('inert', '');
      drawer.inert = true;
    }
    if (openBtn) openBtn.setAttribute('aria-expanded', String(open));
    document.body.style.overflow = open ? 'hidden' : '';
    if (open && closeBtn) {
      closeBtn.focus();
    } else if (!open && wasOpen && openBtn && openBtn.focus) {
      openBtn.focus();
    }
  }
  if (drawer && !drawer.classList.contains('open')) {
    drawer.setAttribute('inert', '');
    drawer.inert = true;
  }
  if (openBtn) openBtn.addEventListener('click', () => setDrawer(true));
  if (closeBtn) closeBtn.addEventListener('click', () => setDrawer(false));
  if (drawer) {
    drawer.querySelectorAll('a').forEach(a => a.addEventListener('click', () => setDrawer(false)));
  }

  /* ---- Scroll Reveal Observer (safe for rapid scrolling) ---- */
  const reveals = document.querySelectorAll('.reveal');
  function revealInView() {
    const vh = window.innerHeight || 900;
    reveals.forEach(el => {
      if (el.classList.contains('visible')) return;
      if (el.getBoundingClientRect().top < vh + 120) el.classList.add('visible');
    });
  }
  if (prefersReduced || !('IntersectionObserver' in window)) {
    reveals.forEach(el => el.classList.add('visible'));
  } else {
    const io = new IntersectionObserver((entries) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          entry.target.classList.add('visible');
          io.unobserve(entry.target);
        }
      });
    }, { threshold: 0.01, rootMargin: '0px 0px 80px 0px' });
    reveals.forEach(el => io.observe(el));
    revealInView();
    window.addEventListener('scroll', revealInView, { passive: true });
  }

  /* ---- Marquee Pause Button Support ---- */
  const marquee = document.querySelector('.marquee-band');
  if (marquee) {
    marquee.addEventListener('click', () => marquee.classList.toggle('paused'));
  }

  /* ---- Data Cache for Case Studies & Gallery Lightbox ---- */
  let portfolioData = window.__PORTFOLIO_DATA__ || null;

  const modal = document.getElementById('case-modal');
  const modalBody = document.getElementById('case-modal-body');
  const modalTitle = document.getElementById('case-modal-title');
  const modalHeaderActions = document.getElementById('case-modal-header-actions');
  const modalClose = document.querySelector('[data-modal-close]');
  let lastFocus = null;
  let activeProjectId = null;

  const MODAL_I18N = {
    en: {
      openFullPage: 'View Full Case Study',
      viewFullSize: 'Open Full Size',
      fullscreen: 'Full Screen',
      exitFullscreen: 'Exit Full Screen',
      backToProject: 'Back to Project',
      clickZoom: 'Click image to enlarge'
    },
    de: {
      openFullPage: 'Vollständige Fallstudie',
      viewFullSize: 'In voller Größe öffnen',
      fullscreen: 'Vollbild',
      exitFullscreen: 'Vollbild beenden',
      backToProject: 'Zurück zum Projekt',
      clickZoom: 'Bild zum Vergrößern anklicken'
    },
    bn: {
      openFullPage: 'পূর্ণ কেস স্টাডি দেখুন',
      viewFullSize: 'পূর্ণ আকারে দেখুন',
      fullscreen: 'ফুল স্ক্রিন',
      exitFullscreen: 'ফুল স্ক্রিন বন্ধ করুন',
      backToProject: 'প্রকল্পে ফিরে যান',
      clickZoom: 'বড় করে দেখতে ছবিতে ক্লিক করুন'
    }
  };
  const mText = MODAL_I18N[lang] || MODAL_I18N.en;
  const routePrefix = lang === 'en' ? '' : `/${lang}`;

  function pick(val) {
    if (!val) return '';
    if (typeof val === 'string') return val;
    return val[lang] || val.en || '';
  }

  function escapeHtml(s) {
    return String(s || '').replace(/[&<>"']/g, ch => ({
      '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'
    }[ch]));
  }

  function showModal(focusEl) {
    if (!modal) return;
    if (!modal.classList.contains('open')) {
      lastFocus = focusEl || document.activeElement;
    }
    modal.classList.add('open');
    modal.setAttribute('aria-hidden', 'false');
    document.body.style.overflow = 'hidden';
    if (modalClose) modalClose.focus();
  }

  function openCaseStudy(projectId) {
    if (!modal || !portfolioData) return;
    const p = (portfolioData.projects || []).find(item => item.id === projectId);
    if (!p) return;
    activeProjectId = p.id;
    const labels = (portfolioData.ui && portfolioData.ui[lang] && portfolioData.ui[lang].projects.labels) || {};
    const cs = p.caseStudy || {};
    const features = (cs.features && (cs.features[lang] || cs.features.en)) || [];
    const caseUrl = `${routePrefix}/projects/${p.slug}/`;
    const isVisual = (p.visualType === 'editorial' || p.visualType === 'screenshot') && p.image;
    const visualNote = isVisual ? (labels.visualNoteReal || 'Editorial visual') : (labels.visualNoteSpec || 'Specification');

    modalTitle.textContent = p.title;
    modal.classList.remove('is-lightbox');
    if (modalHeaderActions) {
      modalHeaderActions.innerHTML = `<a class="btn btn-outline btn-sm" href="${escapeHtml(caseUrl)}">${escapeHtml(mText.openFullPage)} →</a>`;
    }

    const logoBadge = (p.logo && p.logoKind === 'official')
      ? `<img src="${escapeHtml(p.logo)}" alt="${escapeHtml(p.title)} logo" style="width:40px;height:40px;object-fit:contain;border-radius:6px;border:1px solid var(--border-hairline);background:var(--bg-canvas);padding:4px;" />`
      : '';
    const linksHtml = [
      `<a class="btn btn-primary" href="${escapeHtml(caseUrl)}">${escapeHtml(mText.openFullPage)} →</a>`,
      p.liveUrl ? `<a class="btn btn-outline" href="${escapeHtml(p.liveUrl)}" target="_blank" rel="noopener noreferrer">${escapeHtml((portfolioData.ui[lang]?.projects?.liveLink) || 'Live Site')} ↗</a>` : '',
      p.repoUrl ? `<a class="btn btn-outline" href="${escapeHtml(p.repoUrl)}" target="_blank" rel="noopener noreferrer">${escapeHtml((portfolioData.ui[lang]?.projects?.repoLink) || 'Repository')} ↗</a>` : ''
    ].filter(Boolean).join('');

    const heroVisualHtml = isVisual
      ? `<button type="button" class="modal-case-img-btn" data-gallery-src="${escapeHtml(p.image)}" data-gallery-title="${escapeHtml(p.title)}" data-gallery-caption="${escapeHtml(visualNote)}" data-from-project="${escapeHtml(p.id)}" aria-label="${escapeHtml(p.title)} — ${escapeHtml(mText.clickZoom)}">
           <img class="modal-hero-img" src="${escapeHtml(p.image)}" alt="${escapeHtml(p.title)}" />
           <span class="modal-img-hint">${escapeHtml(mText.clickZoom)} ↗</span>
         </button>`
      : `<div class="spec-plate" style="border:1px solid var(--border-hairline);margin-bottom:1.5rem;min-height:170px;">
           <div class="spec-grid-bg" aria-hidden="true"></div>
           <div class="spec-top"><span class="spec-index">${escapeHtml(p.spec?.index || '')}</span><span class="spec-lang">${escapeHtml(p.spec?.language || '')}</span></div>
           ${(p.logo && p.logoKind === 'banner') ? `<img class="spec-banner-img" src="${escapeHtml(p.logo)}" alt="${escapeHtml(p.title)} banner" />` : ''}
           <div class="spec-repo"><span class="pulse-dot-inline" aria-hidden="true"></span><span>${escapeHtml(p.spec?.repo || p.title)}</span></div>
           <div class="spec-metrics">${(p.spec?.metrics || []).map(m => `<span class="spec-metric">${escapeHtml(m)}</span>`).join('')}</div>
         </div>`;

    modalBody.innerHTML = `
      ${heroVisualHtml}
      <div style="display:flex;align-items:center;gap:0.85rem;margin-bottom:0.85rem;">${logoBadge}<p class="eyebrow" style="margin:0;">${escapeHtml(visualNote)} · ${escapeHtml(pick(p.status))} · ${escapeHtml(p.year || '')}</p></div>
      <p style="font-size:1.08rem;color:var(--text-primary);margin-bottom:1.5rem;">${escapeHtml(pick(cs.overview) || pick(p.summary))}</p>
      <div class="case-grid">
        <div class="case-block">
          <h4>${escapeHtml(labels.problem || 'Context')}</h4>
          <p>${escapeHtml(pick(cs.problem))}</p>
        </div>
        <div class="case-block">
          <h4>${escapeHtml(labels.features || 'Verified Features')}</h4>
          <ul>${features.map(f => `<li>— ${escapeHtml(f)}</li>`).join('')}</ul>
        </div>
        <div class="case-block">
          <h4>${escapeHtml(labels.tools || 'Tools')}</h4>
          <p>${escapeHtml(pick(cs.tools))}</p>
        </div>
        <div class="case-block">
          <h4>${escapeHtml(labels.contribution || 'Contribution')}</h4>
          <p>${escapeHtml(pick(cs.contribution))}</p>
        </div>
      </div>
      <div class="project-note" style="margin-top:1.75rem;"><strong>${escapeHtml(labels.decisions || 'Scope')}:</strong> ${escapeHtml(pick(cs.decisions))}</div>
      <div class="hero-actions" style="margin-top:1.75rem;">${linksHtml}</div>
    `;
    modalBody.parentElement.scrollTop = 0;
    showModal(document.activeElement);
  }

  function openLightbox(opts) {
    if (!modal || !modalBody || !modalTitle || !opts || !opts.src) return;
    const fromProject = opts.fromProject || '';
    modalTitle.textContent = opts.title || 'Photograph';
    modal.classList.add('is-lightbox');
    if (modalHeaderActions) {
      modalHeaderActions.innerHTML = fromProject
        ? `<button type="button" class="btn btn-outline btn-sm" data-back-project="${escapeHtml(fromProject)}">← ${escapeHtml(mText.backToProject)}</button>`
        : '';
    }
    modalBody.innerHTML = `
      <div class="modal-lightbox-stage" id="lightbox-stage">
        <img class="modal-lightbox-img" src="${escapeHtml(opts.src)}" alt="${escapeHtml(opts.title || '')}" />
      </div>
      ${opts.caption ? `<p class="modal-lightbox-caption">${escapeHtml(opts.caption)}</p>` : ''}
      <div class="modal-lightbox-toolbar">
        <button type="button" class="btn btn-outline btn-sm" data-lightbox-fullscreen>${escapeHtml(mText.fullscreen)}</button>
        <a class="btn btn-primary btn-sm" href="${escapeHtml(opts.src)}" target="_blank" rel="noopener noreferrer">${escapeHtml(mText.viewFullSize)} ↗</a>
      </div>
    `;
    modalBody.parentElement.scrollTop = 0;
    showModal(opts.triggerEl || document.activeElement);
  }

  function closeModal() {
    if (!modal) return;
    if (document.fullscreenElement) {
      document.exitFullscreen().catch(() => {});
    }
    modal.classList.remove('open', 'is-lightbox');
    modal.setAttribute('aria-hidden', 'true');
    document.body.style.overflow = '';
    activeProjectId = null;
    if (modalHeaderActions) modalHeaderActions.innerHTML = '';
    if (lastFocus && lastFocus.focus) lastFocus.focus();
  }

  document.addEventListener('fullscreenchange', () => {
    const isFs = Boolean(document.fullscreenElement);
    document.querySelectorAll('[data-lightbox-fullscreen]').forEach(btn => {
      btn.textContent = isFs ? mText.exitFullscreen : mText.fullscreen;
    });
  });

  document.addEventListener('click', (e) => {
    const backBtn = e.target.closest('[data-back-project]');
    if (backBtn) {
      e.preventDefault();
      openCaseStudy(backBtn.getAttribute('data-back-project'));
      return;
    }

    const fsBtn = e.target.closest('[data-lightbox-fullscreen]');
    if (fsBtn) {
      const stage = document.getElementById('lightbox-stage');
      if (document.fullscreenElement) {
        document.exitFullscreen().catch(() => {});
      } else if (stage && stage.requestFullscreen) {
        stage.requestFullscreen().catch(() => {});
      } else {
        const img = stage && stage.querySelector('img');
        if (img && img.src) window.open(img.src, '_blank', 'noopener,noreferrer');
      }
      return;
    }

    const gItem = e.target.closest('[data-gallery-src]');
    if (gItem) {
      e.preventDefault();
      openLightbox({
        src: gItem.getAttribute('data-gallery-src'),
        title: gItem.getAttribute('data-gallery-title') || 'Photography',
        caption: gItem.getAttribute('data-gallery-caption') || '',
        fromProject: gItem.getAttribute('data-from-project') || '',
        triggerEl: gItem
      });
      return;
    }

    const card = e.target.closest('[data-project-id]');
    if (card && !e.target.closest('a[target="_blank"]')) {
      if (!e.metaKey && !e.ctrlKey && !e.shiftKey && !e.altKey && e.button === 0) {
        e.preventDefault();
        openCaseStudy(card.getAttribute('data-project-id'));
      }
    }
  });

  document.addEventListener('keydown', (e) => {
    if (e.key === 'Tab' && modal && modal.classList.contains('open')) {
      const focusable = Array.from(modal.querySelectorAll('a[href], button:not([disabled]), input:not([disabled]), textarea:not([disabled]), [tabindex]:not([tabindex="-1"])'))
        .filter(el => el.offsetParent !== null);
      if (focusable.length > 0) {
        const first = focusable[0];
        const last = focusable[focusable.length - 1];
        if (e.shiftKey && document.activeElement === first) {
          e.preventDefault();
          last.focus();
        } else if (!e.shiftKey && document.activeElement === last) {
          e.preventDefault();
          first.focus();
        }
      }
      return;
    }
    if (e.key === 'Escape') {
      if (document.fullscreenElement) {
        document.exitFullscreen().catch(() => {});
        return;
      }
      if (modal && modal.classList.contains('open')) {
        closeModal();
      }
      setDrawer(false);
      return;
    }
    if ((e.key === 'Enter' || e.key === ' ') && e.target.matches('[data-gallery-src]') && !e.target.matches('a, button')) {
      e.preventDefault();
      e.target.click();
    }
  });
  if (modalClose) modalClose.addEventListener('click', closeModal);
  if (modal) modal.addEventListener('click', (e) => { if (e.target === modal) closeModal(); });

  /* ---- Contact Form → Cloudflare Worker API ---- */
  const contactForm = document.getElementById('contact-form');
  if (contactForm) {
    contactForm.addEventListener('submit', async (e) => {
      e.preventDefault();
      const status = contactForm.querySelector('.form-status');
      const submitBtn = contactForm.querySelector('button[type="submit"]');
      const uiContact = (portfolioData && portfolioData.ui && portfolioData.ui[lang] && portfolioData.ui[lang].contact) || {};
      const payload = {
        name: contactForm.name.value.trim(),
        email: contactForm.email.value.trim(),
        subject: contactForm.subject.value.trim(),
        message: contactForm.message.value.trim(),
        lang,
        website: contactForm.website ? contactForm.website.value : ''
      };
      if (!payload.name || !payload.email || !payload.message) return;
      submitBtn.disabled = true;
      status.textContent = uiContact.sending || 'Sending…';
      try {
        const res = await fetch(`${apiBase}/api/public/contact`, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify(payload)
        });
        if (!res.ok) throw new Error('HTTP ' + res.status);
        status.textContent = uiContact.sent || 'Message sent.';
        contactForm.reset();
      } catch (err) {
        status.textContent = uiContact.error || 'Unable to send right now. Please connect via LinkedIn or GitHub.';
      } finally {
        submitBtn.disabled = false;
      }
    });
  }

  function safeHref(u) {
    const s = String(u || '').trim();
    if (/^(https?:\/\/|\/)/i.test(s)) return escapeHtml(s);
    return '';
  }

  /* ---- Dynamic CMS Hydration for ALL Admin-Managed Collections ---- */
  if (apiBase && document.getElementById('gallery-container')) {
    fetch(`${apiBase}/api/public/gallery`, { method: 'GET' })
      .then(r => (r.ok ? r.json() : null))
      .then(data => {
        if (!data || !Array.isArray(data.items) || data.items.length === 0) return;
        const container = document.getElementById('gallery-container');
        container.classList.remove('gallery-empty');
        container.classList.add('gallery-grid');
        container.innerHTML = data.items.map(item => {
          const caption = (item.caption && (item.caption[lang] || item.caption.en || item.caption.de || item.caption.bn)) || '';
          const alt = (item.alt && (item.alt[lang] || item.alt.en)) || caption || 'Photograph';
          const meta = [item.takenDate, item.location].filter(Boolean).join(' · ');
          const imgUrl = item.thumbUrl || item.url;
          return `<figure class="gallery-item">
            <button type="button" class="lightbox-btn" aria-label="${escapeHtml(alt)}" data-gallery-src="${safeHref(item.url)}" data-gallery-title="${escapeHtml(alt)}" data-gallery-caption="${escapeHtml([caption, meta].filter(Boolean).join(' — '))}">
              <img src="${safeHref(imgUrl)}" alt="${escapeHtml(alt)}" width="640" height="480" loading="lazy" />
            </button>
            ${(caption || meta) ? `<figcaption class="gallery-caption">${escapeHtml(caption)}${meta ? `<br><span style="font-size:0.75rem;color:var(--text-muted);">${escapeHtml(meta)}</span>` : ''}</figcaption>` : ''}
          </figure>`;
        }).join('');
      })
      .catch(() => { /* Keep graceful static baseline */ });
  }

  function hydrateCollection(col, targetEl, renderFn, existingSelector) {
    if (!apiBase || !targetEl) return;
    fetch(`${apiBase}/api/public/items/${col}`)
      .then(r => (r.ok ? r.json() : null))
      .then(data => {
        if (!data || !Array.isArray(data.items) || !data.items.length) return;
        const existingKeys = new Set(
          existingSelector
            ? Array.from(targetEl.querySelectorAll(existingSelector)).map(el => el.textContent.trim().toLowerCase())
            : []
        );
        data.items.slice().reverse().forEach((it, idx) => {
          const d = it.data || {};
          const key = (pick(d.title) || pick(d.question) || '').trim().toLowerCase();
          if (!key || existingKeys.has(key)) return;
          existingKeys.add(key);
          const node = renderFn(d, idx, it);
          if (node) targetEl.prepend(node);
        });
      })
      .catch(() => {});
  }

  hydrateCollection('certificates', document.querySelector('#certificates .cert-table'), d => {
    const title = pick(d.title);
    if (!title) return null;
    const url = safeHref(d.url);
    const row = document.createElement('div');
    row.className = 'cert-row reveal visible';
    row.innerHTML = `<div class="cert-date">${escapeHtml(d.date || '')}</div><div class="cert-name">${escapeHtml(title)}</div><div class="cert-issuer">${escapeHtml(d.issuer || '')}</div>${url ? `<a class="cert-link" href="${url}" target="_blank" rel="noopener noreferrer">Verify Credential ↗</a>` : '<span></span>'}`;
    return row;
  }, '.cert-name');

  hydrateCollection('qualifications', document.querySelector('#education .ledger'), d => {
    const title = pick(d.title);
    if (!title) return null;
    const period = [d.startDate, d.endDate || (d.ongoing ? 'Present' : '')].filter(Boolean).join(' – ');
    const desc = pick(d.description);
    const row = document.createElement('div');
    row.className = 'ledger-row reveal visible';
    row.innerHTML = `<div class="ledger-period">${escapeHtml(period)}</div><div><h3 class="ledger-title">${escapeHtml(title)}</h3><div class="ledger-org">${escapeHtml([d.institution, d.location].filter(Boolean).join(', '))}</div>${desc ? `<p class="ledger-desc">${escapeHtml(desc)}</p>` : ''}</div><div class="ledger-badge">${escapeHtml(d.credentialType || '')}</div>`;
    return row;
  }, '.ledger-title');

  hydrateCollection('experience', document.querySelector('#experience .ledger'), d => {
    const title = pick(d.title);
    if (!title) return null;
    const desc = pick(d.description);
    const row = document.createElement('div');
    row.className = 'ledger-row reveal visible';
    row.innerHTML = `<div class="ledger-period">${escapeHtml(pick(d.period) || '')}</div><div><h3 class="ledger-title">${escapeHtml(title)}</h3><div class="ledger-org">${escapeHtml(d.organization || '')}</div>${desc ? `<p class="ledger-desc">${escapeHtml(desc)}</p>` : ''}</div><div class="ledger-badge"></div>`;
    return row;
  }, '.ledger-title');

  hydrateCollection('skills', document.querySelector('#skills .skills-focused-grid'), d => {
    const title = pick(d.title);
    if (!title) return null;
    const card = document.createElement('article');
    card.className = 'skill-item reveal visible';
    const itemsText = pick(d.items) || pick(d.description) || '';
    card.innerHTML = `<div class="skill-item-top"><span class="skill-num">${escapeHtml(d.code || '•')}</span><span class="skill-type">CMS</span></div><h3 class="skill-title">${escapeHtml(title)}</h3>${itemsText ? `<p style="font-size:0.86rem;color:var(--text-secondary);margin:0;">${escapeHtml(itemsText)}</p>` : ''}`;
    return card;
  }, '.skill-title');

  hydrateCollection('projects', document.querySelector('#projects .projects-grid'), d => {
    const title = pick(d.title);
    if (!title) return null;
    const desc = pick(d.description);
    const live = safeHref(d.liveUrl);
    const repo = safeHref(d.repoUrl);
    const card = document.createElement('article');
    card.className = 'project-card reveal visible';
    card.innerHTML = `<div class="project-body"><h3 class="project-title">${escapeHtml(title)}</h3>${desc ? `<p class="project-summary">${escapeHtml(desc)}</p>` : ''}<div class="hero-actions" style="margin-top:0.75rem;">${live ? `<a class="btn btn-primary btn-sm" href="${live}" target="_blank" rel="noopener noreferrer">Live Site ↗</a>` : ''}${repo ? `<a class="btn btn-outline btn-sm" href="${repo}" target="_blank" rel="noopener noreferrer">Repository ↗</a>` : ''}</div></div>`;
    return card;
  }, '.project-title');

  hydrateCollection('faq', document.getElementById('faq-list'), (d, idx) => {
    const q = pick(d.question);
    const a = pick(d.answer);
    if (!q || !a) return null;
    const pid = `faq-cms-${idx}`;
    const item = document.createElement('div');
    item.className = 'faq-item';
    item.setAttribute('data-cat', String(d.category || 'general').toLowerCase());
    item.innerHTML = `<button class="faq-trigger" type="button" aria-expanded="false" aria-controls="${pid}"><span>${escapeHtml(q)}</span><span class="faq-icon" aria-hidden="true">+</span></button><div class="faq-panel" id="${pid}" hidden><p>${escapeHtml(a)}</p></div>`;
    const btn = item.querySelector('.faq-trigger');
    const panel = item.querySelector('.faq-panel');
    const icon = item.querySelector('.faq-icon');
    btn.addEventListener('click', () => {
      const exp = btn.getAttribute('aria-expanded') === 'true';
      btn.setAttribute('aria-expanded', String(!exp));
      icon.textContent = exp ? '+' : '−';
      panel.hidden = exp;
    });
    return item;
  }, '.faq-trigger');

  hydrateCollection('qa', document.querySelector('.qa-grid'), d => {
    const q = pick(d.question);
    const a = pick(d.answer);
    if (!q || !a) return null;
    const card = document.createElement('article');
    card.className = 'qa-card';
    card.innerHTML = `${d.category ? `<span class="qa-topic">${escapeHtml(d.category)}</span>` : ''}<h2>${escapeHtml(q)}</h2><p>${escapeHtml(a)}</p>`;
    return card;
  }, 'h2');
  /* ---- Desktop Navigation Dropdown ---- */
  document.querySelectorAll('.nav-dropdown').forEach(dd => {
    const trigger = dd.querySelector('.nav-dropdown-trigger');
    if (!trigger) return;
    trigger.addEventListener('click', (e) => {
      e.stopPropagation();
      const open = !dd.classList.contains('open');
      document.querySelectorAll('.nav-dropdown').forEach(other => {
        other.classList.remove('open');
        const t = other.querySelector('.nav-dropdown-trigger');
        if (t) t.setAttribute('aria-expanded', 'false');
      });
      dd.classList.toggle('open', open);
      trigger.setAttribute('aria-expanded', String(open));
    });
  });
  document.addEventListener('click', () => {
    document.querySelectorAll('.nav-dropdown').forEach(dd => {
      dd.classList.remove('open');
      const t = dd.querySelector('.nav-dropdown-trigger');
      if (t) t.setAttribute('aria-expanded', 'false');
    });
  });

  /* ---- FAQ Search, Category Filter & Accessible Accordion ---- */
  const faqList = document.getElementById('faq-list');
  if (faqList) {
    const searchInput = document.getElementById('faq-search');
    const catBtns = document.querySelectorAll('[data-faq-cat]');
    const items = [...faqList.querySelectorAll('.faq-item')];
    const emptyMsg = document.getElementById('faq-empty');
    let activeCat = 'all';

    function filterFaq() {
      const q = (searchInput ? searchInput.value : '').trim().toLowerCase();
      let shown = 0;
      items.forEach(item => {
        const matchCat = activeCat === 'all' || item.getAttribute('data-cat') === activeCat;
        const matchText = !q || item.textContent.toLowerCase().includes(q);
        const show = matchCat && matchText;
        item.hidden = !show;
        if (show) shown++;
      });
      if (emptyMsg) emptyMsg.hidden = shown > 0;
    }

    if (searchInput) searchInput.addEventListener('input', filterFaq);
    catBtns.forEach(btn => {
      btn.addEventListener('click', () => {
        activeCat = btn.getAttribute('data-faq-cat');
        catBtns.forEach(b => {
          b.classList.toggle('active', b === btn);
          b.setAttribute('aria-pressed', String(b === btn));
        });
        filterFaq();
      });
    });

    faqList.querySelectorAll('.faq-trigger').forEach(btn => {
      btn.addEventListener('click', () => {
        const expanded = btn.getAttribute('aria-expanded') === 'true';
        const panel = document.getElementById(btn.getAttribute('aria-controls'));
        btn.setAttribute('aria-expanded', String(!expanded));
        const icon = btn.querySelector('.faq-icon');
        if (icon) icon.textContent = expanded ? '+' : '−';
        if (panel) panel.hidden = expanded;
      });
    });
  }

  /* ---- Q&A Question Form (reuses existing /api/public/contact safely) ---- */
  const qaForm = document.getElementById('qa-form');
  if (qaForm) {
    qaForm.addEventListener('submit', async (e) => {
      e.preventDefault();
      const status = qaForm.querySelector('.form-status');
      const submitBtn = qaForm.querySelector('button[type="submit"]');
      const payload = {
        name: qaForm.name.value.trim(),
        email: qaForm.email.value.trim(),
        subject: '[Q&A Question] ' + (qaForm.subject.value.trim() || 'Portfolio Question'),
        message: qaForm.message.value.trim(),
        lang,
        website: qaForm.website ? qaForm.website.value : ''
      };
      if (!payload.name || !payload.email || !payload.message) return;
      submitBtn.disabled = true;
      status.textContent = qaForm.getAttribute('data-sending') || 'Submitting…';
      try {
        const res = await fetch(`${apiBase}/api/public/contact`, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify(payload)
        });
        if (!res.ok) throw new Error('HTTP ' + res.status);
        status.textContent = qaForm.getAttribute('data-sent') || 'Question submitted for review.';
        qaForm.reset();
      } catch (_) {
        status.textContent = qaForm.getAttribute('data-error') || 'Unable to submit right now. Please use the Contact page.';
      } finally {
        submitBtn.disabled = false;
      }
    });
  }

  /* ---- Staggered Reveal Delay & Active Nav Scrollspy ---- */
  document.querySelectorAll('.capabilities-grid .cap-card, .projects-grid .project-card, .languages-grid .language-card').forEach((el, idx) => {
    el.style.setProperty('--stagger', String(idx % 6));
  });

  const navAnchorLinks = Array.from(document.querySelectorAll('.primary-nav .nav-link[href^="#"]'));
  if (navAnchorLinks.length > 0) {
    const targets = navAnchorLinks
      .map(link => ({ link, el: document.getElementById(link.getAttribute('href').slice(1)) }))
      .filter(t => t.el);
    function updateActiveNav() {
      const y = window.scrollY + 180;
      let current = null;
      targets.forEach(t => {
        const top = t.el.offsetTop;
        const bottom = top + t.el.offsetHeight;
        if (y >= top && y < bottom) current = t.link;
      });
      navAnchorLinks.forEach(l => l.classList.toggle('is-active', l === current));
    }
    window.addEventListener('scroll', updateActiveNav, { passive: true });
    updateActiveNav();
  }

  /* ---- GSAP + ScrollTrigger Hyper-Scroll Choreography ---- */
  function initHyperScroll() {
    if (prefersReduced || !window.gsap || !window.ScrollTrigger) return;
    const gsap = window.gsap;
    const ScrollTrigger = window.ScrollTrigger;
    gsap.registerPlugin(ScrollTrigger);

    const mm = gsap.matchMedia();
    mm.add('(min-width: 1024px) and (prefers-reduced-motion: no-preference)', () => {
      // Chapter 1: Hero scrubbed parallax depth
      gsap.to('.hero-title', {
        y: -44,
        opacity: 0.82,
        ease: 'none',
        scrollTrigger: { trigger: '.hero', start: 'top top', end: 'bottom top', scrub: 0.6 }
      });
      gsap.to('.hero-portrait-wrap .portrait-frame img', {
        scale: 1.035,
        ease: 'none',
        scrollTrigger: { trigger: '.hero', start: 'top top', end: 'bottom top', scrub: 0.8 }
      });

      // Chapter 3: Capabilities scrubbed horizontal rule
      const capFill = document.querySelector('.cap-progress-fill');
      if (capFill) {
        gsap.fromTo(capFill, { scaleX: 0 }, {
          scaleX: 1,
          ease: 'none',
          scrollTrigger: { trigger: '#skills', start: 'top 75%', end: 'bottom 50%', scrub: 0.5 }
        });
      }

      // Chapter 5: Community live capture subtle depth glide
      gsap.fromTo('.community-media', { y: 24 }, {
        y: -18,
        ease: 'none',
        scrollTrigger: { trigger: '#community', start: 'top 85%', end: 'bottom 20%', scrub: 0.7 }
      });
    });

    window.addEventListener('load', () => ScrollTrigger.refresh());
    if (document.fonts && document.fonts.ready) {
      document.fonts.ready.then(() => ScrollTrigger.refresh());
    }
  }
  initHyperScroll();
})();
