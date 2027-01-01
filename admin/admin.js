/* Portfolio CMS Admin — Free, Secure, Human-Friendly, Zero Jargon
   - Dual Cookie + Bearer session · CSRF protected · Zero email exposed
   - Local EXIF DateTime/GPS reader (zero external services, EXIF stripped via WebP canvas)
   - 3-Language (EN/DE/BN) Gallery, Certificates, Qualifications, Projects, Skills, Experience, FAQ & Q&A
   - Custom modals/confirmations (zero browser alert/confirm/prompt) */
(function () {
  'use strict';

  const root = document.getElementById('admin-app');
  const apiBase = document.body.getAttribute('data-api-base') || '';
  const TOKEN_KEY = 'shovo_admin_token';
  const CSRF_KEY = 'shovo_admin_csrf';

  const state = {
    signedIn: false,
    csrfToken: sessionStorage.getItem(CSRF_KEY) || '',
    sessionToken: sessionStorage.getItem(TOKEN_KEY) || '',
    tab: 'overview',
    subCollection: 'projects',
    messages: [],
    gallery: [],
    activity: [],
    items: { certificates: [], qualifications: [], experience: [], skills: [], projects: [], faq: [], qa: [] },
    errors: { messages: null, gallery: null, activity: null },
    uploadQueue: [],
    gallerySearch: '',
    galleryYear: 'all',
    toast: ''
  };

  function saveAuth(token, csrf) {
    state.sessionToken = token || '';
    state.csrfToken = csrf || '';
    if (token) sessionStorage.setItem(TOKEN_KEY, token);
    else sessionStorage.removeItem(TOKEN_KEY);
    if (csrf) sessionStorage.setItem(CSRF_KEY, csrf);
    else sessionStorage.removeItem(CSRF_KEY);
  }

  function clearAuth() {
    state.signedIn = false;
    saveAuth('', '');
  }

  function esc(s) {
    return String(s || '').replace(/[&<>"']/g, ch => ({
      '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'
    }[ch]));
  }

  function showToast(msg) {
    state.toast = msg;
    const el = document.getElementById('admin-toast');
    if (el) {
      el.textContent = msg;
      el.classList.add('show');
      setTimeout(() => el.classList.remove('show'), 3200);
    }
  }

  function friendlyAction(code) {
    const map = {
      login_success: 'Signed in',
      login_failed: 'Failed sign-in attempt',
      logout: 'Signed out',
      password_changed: 'Password updated',
      gallery_upload: 'Added a photo to Gallery',
      gallery_update: 'Updated a photo',
      gallery_delete: 'Deleted a photo',
      asset_upload: 'Uploaded an image',
      message_delete: 'Deleted a message',
      cms_reorder: 'Reordered items'
    };
    if (map[code]) return map[code];
    const [col, act] = String(code).split('_');
    if (act === 'add') return `Added ${col} entry`;
    if (act === 'update') return `Updated ${col} entry`;
    if (act === 'delete') return `Deleted ${col} entry`;
    return code;
  }

  async function api(path, opts = {}) {
    const headers = new Headers(opts.headers || {});
    if (state.sessionToken) headers.set('Authorization', `Bearer ${state.sessionToken}`);
    if (opts.method && opts.method !== 'GET' && state.csrfToken) {
      headers.set('X-CSRF-Token', state.csrfToken);
    }
    const res = await fetch(`${apiBase}${path}`, { ...opts, headers, credentials: 'include' });
    const data = await res.json().catch(() => ({}));
    if (res.status === 401 && path !== '/api/admin/auth/login') {
      clearAuth();
      renderLogin('Your session expired. Please sign in again.');
      const err = new Error('Unauthorized');
      err.isAuth = true;
      throw err;
    }
    if (!res.ok) throw new Error(data.error || `Request failed (${res.status})`);
    return data;
  }

  /* ---- Lightweight Local JPEG EXIF Reader (Zero external network calls!) ---- */
  async function readExifMeta(file) {
    const out = { date: '', gps: '' };
    if (file.type !== 'image/jpeg') return out;
    try {
      const buf = await file.slice(0, 128 * 1024).arrayBuffer();
      const view = new DataView(buf);
      if (view.getUint16(0, false) !== 0xFFD8) return out;
      let offset = 2;
      while (offset + 4 < view.byteLength) {
        const marker = view.getUint16(offset, false);
        offset += 2;
        if (marker === 0xFFE1) {
          const len = view.getUint16(offset, false);
          if (offset + 8 < view.byteLength && view.getUint32(offset + 2, false) === 0x45786966) {
            const tiff = offset + 8;
            const little = view.getUint16(tiff, false) === 0x4949;
            const readStr = (pos, n) => {
              let s = '';
              for (let i = 0; i < n && tiff + pos + i < view.byteLength; i++) {
                const c = view.getUint8(tiff + pos + i);
                if (c === 0) break;
                s += String.fromCharCode(c);
              }
              return s;
            };
            const firstIfd = view.getUint32(tiff + 4, little);
            const scanIfd = (ifdOff) => {
              const base = tiff + ifdOff;
              if (base + 2 >= view.byteLength) return;
              const entries = view.getUint16(base, little);
              for (let i = 0; i < entries; i++) {
                const e = base + 2 + i * 12;
                if (e + 12 > view.byteLength) break;
                const tag = view.getUint16(e, little);
                const count = view.getUint32(e + 4, little);
                const valOff = view.getUint32(e + 8, little);
                if ((tag === 0x9003 || tag === 0x0132) && !out.date && count >= 10) {
                  const raw = readStr(valOff, 19);
                  const m = raw.match(/^(\d{4}):(\d{2}):(\d{2})/);
                  if (m) out.date = `${m[1]}-${m[2]}-${m[3]}`;
                } else if (tag === 0x8769) {
                  scanIfd(valOff);
                } else if (tag === 0x8825) {
                  out.gps = 'GPS metadata detected (stripped from public image)';
                }
              }
            };
            scanIfd(firstIfd);
          }
          break;
        } else if ((marker & 0xFF00) !== 0xFF00) {
          break;
        } else {
          offset += view.getUint16(offset, false);
        }
      }
    } catch (_) {}
    return out;
  }

  /* ---- WebP Re-encoder (automatically strips all EXIF/GPS metadata!) ---- */
  async function convertToWebP(file, maxWidth = 1600, quality = 0.84) {
    const img = new Image();
    const url = URL.createObjectURL(file);
    await new Promise((resolve, reject) => {
      img.onload = resolve;
      img.onerror = reject;
      img.src = url;
    });
    URL.revokeObjectURL(url);
    const scale = Math.min(1, maxWidth / img.naturalWidth);
    const canvas = document.createElement('canvas');
    canvas.width = Math.round(img.naturalWidth * scale);
    canvas.height = Math.round(img.naturalHeight * scale);
    canvas.getContext('2d').drawImage(img, 0, 0, canvas.width, canvas.height);
    const blob = await new Promise(resolve => canvas.toBlob(resolve, 'image/webp', quality));
    if (!blob) return file;
    return new File([blob], 'photo.webp', { type: 'image/webp' });
  }

  /* ---- Custom Modal & Confirm Dialog (Zero native alert/confirm/prompt) ---- */
  function openModal(title, bodyHtml, onMount) {
    let wrap = document.getElementById('admin-modal');
    if (!wrap) {
      wrap = document.createElement('div');
      wrap.id = 'admin-modal';
      wrap.className = 'modal-backdrop';
      document.body.appendChild(wrap);
    }
    wrap.innerHTML = `<div class="modal-panel" role="dialog" aria-modal="true" style="max-width:760px;">
      <div class="modal-header"><h3 style="font-size:1.05rem;font-weight:500;">${esc(title)}</h3><button class="icon-btn" type="button" id="am-close" aria-label="Close">×</button></div>
      <div class="modal-content">${bodyHtml}</div>
    </div>`;
    wrap.classList.add('open');
    const close = () => { wrap.classList.remove('open'); wrap.innerHTML = ''; };
    wrap.querySelector('#am-close').addEventListener('click', close);
    wrap.addEventListener('click', (e) => { if (e.target === wrap) close(); }, { once: true });
    if (onMount) onMount(wrap, close);
  }

  function confirmDialog(title, message, onConfirm) {
    openModal(title, `
      <p style="color:var(--text-secondary);margin-bottom:1.5rem;">${esc(message)}</p>
      <div style="display:flex;gap:0.75rem;justify-content:flex-end;">
        <button class="btn btn-outline btn-sm" type="button" id="cf-no">Cancel</button>
        <button class="btn-danger" type="button" id="cf-yes" style="padding:0.45rem 1rem;">Confirm Delete</button>
      </div>`, (wrap, close) => {
      wrap.querySelector('#cf-no').addEventListener('click', close);
      wrap.querySelector('#cf-yes').addEventListener('click', async () => { close(); await onConfirm(); });
    });
  }

  async function loadAll() {
    state.errors = { messages: null, gallery: null, activity: null };
    const [m, g, a] = await Promise.allSettled([
      api('/api/admin/messages'),
      api('/api/admin/gallery'),
      api('/api/admin/audit')
    ]);
    for (const r of [m, g, a]) {
      if (r.status === 'rejected' && r.reason && r.reason.isAuth) return false;
    }
    if (m.status === 'fulfilled') state.messages = m.value.items || [];
    else { state.messages = []; state.errors.messages = m.reason?.message || 'Unable to load messages.'; }
    if (g.status === 'fulfilled') state.gallery = g.value.items || [];
    else { state.gallery = []; state.errors.gallery = g.reason?.message || 'Unable to load gallery.'; }
    if (a.status === 'fulfilled') state.activity = a.value.items || [];
    else { state.activity = []; state.errors.activity = a.reason?.message || 'Unable to load activity.'; }

    const cols = ['certificates', 'qualifications', 'experience', 'skills', 'projects', 'faq', 'qa'];
    const cRes = await Promise.allSettled(cols.map(c => api(`/api/admin/items/${c}`)));
    cols.forEach((c, i) => {
      if (cRes[i].status === 'fulfilled') state.items[c] = cRes[i].value.items || [];
    });
    return true;
  }

  function errorBanner(key) {
    if (!state.errors[key]) return '';
    return `<div class="admin-alert" role="alert">Connection error: ${esc(state.errors[key])} <button class="btn btn-outline btn-sm" data-retry-load type="button" style="margin-left:0.65rem;">Retry</button></div>`;
  }

  function renderLogin(errMsg = '') {
    root.innerHTML = `
      <div class="admin-login-wrap">
        <div class="admin-card">
          <span class="eyebrow" style="margin-bottom:0.75rem;">Private Area</span>
          <h1>Admin Sign In</h1>
          <p style="color:var(--text-secondary);font-size:0.9rem;margin-bottom:1.5rem;">Enter your Admin ID and password to manage your portfolio.</p>
          <form id="login-form" class="contact-form">
            <div class="field"><label for="a-user">Admin ID</label><input id="a-user" name="username" type="text" autocomplete="username" placeholder="Enter your Admin ID" required /></div>
            <div class="field"><label for="a-pass">Password</label><input id="a-pass" name="password" type="password" autocomplete="current-password" placeholder="Enter your password" required /></div>
            <button class="btn btn-primary" type="submit" id="login-submit">Sign In →</button>
            <div class="admin-msg" id="login-msg" role="alert">${esc(errMsg)}</div>
          </form>
          <p style="margin-top:1.5rem;font-size:0.8rem;color:var(--text-muted);"><a href="/">← Back to portfolio</a></p>
        </div>
      </div>`;

    document.getElementById('login-form').addEventListener('submit', async (e) => {
      e.preventDefault();
      const msg = document.getElementById('login-msg');
      const btn = document.getElementById('login-submit');
      btn.disabled = true;
      msg.textContent = 'Checking credentials…';
      try {
        const res = await api('/api/admin/auth/login', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ username: e.target.username.value.trim(), password: e.target.password.value })
        });
        state.signedIn = true;
        saveAuth(res.sessionToken, res.csrfToken);
        const ok = await loadAll();
        if (ok) renderShell();
      } catch (err) {
        if (!err.isAuth) msg.textContent = err.message || 'Sign-in failed.';
      } finally {
        btn.disabled = false;
      }
    });
  }

  function renderOverview() {
    return `
      <div class="admin-stats">
        <div class="admin-stat"><span>Messages</span><strong>${state.errors.messages ? '!' : state.messages.length}</strong><button class="btn btn-outline btn-sm" data-goto="messages" type="button">Open Inbox →</button></div>
        <div class="admin-stat"><span>Gallery Photos</span><strong>${state.errors.gallery ? '!' : state.gallery.length}</strong><button class="btn btn-outline btn-sm" data-goto="gallery" type="button">Manage Gallery →</button></div>
        <div class="admin-stat"><span>Certificates</span><strong>${state.items.certificates.length}</strong><button class="btn btn-outline btn-sm" data-goto="certificates" type="button">Manage →</button></div>
        <div class="admin-stat"><span>Qualifications</span><strong>${state.items.qualifications.length}</strong><button class="btn btn-outline btn-sm" data-goto="qualifications" type="button">Manage →</button></div>
      </div>
      <div class="admin-panel">
        <h2>Quick Guide</h2>
        <ul class="admin-help">
          <li><strong>Gallery:</strong> Select one or more photos, preview them live, add English / German / Bengali captions, date &amp; location, edit anytime. EXIF/GPS metadata is stripped automatically from public images.</li>
          <li><strong>Certificates &amp; Qualifications:</strong> Add new credentials anytime without editing code. New published items appear automatically on your website.</li>
          <li><strong>Content:</strong> Manage Projects, Skills, Experience, FAQ &amp; Q&amp;A with structured multilingual forms.</li>
          <li><strong>Messages:</strong> Read and manage inquiries from your Contact and Q&amp;A forms.</li>
        </ul>
      </div>`;
  }

  function renderMessages() {
    if (state.errors.messages) return `<div class="admin-panel"><h2>Inbox</h2>${errorBanner('messages')}</div>`;
    if (!state.messages.length) return `<div class="admin-panel"><h2>Inbox</h2><p class="admin-sub">Your inbox is empty.</p></div>`;
    return `<div class="admin-panel"><h2>Inbox (${state.messages.length})</h2>${state.messages.map(m => `
      <div class="admin-msg-card">
        <div class="admin-msg-head"><div><strong>${esc(m.name)}</strong> <span class="admin-sub">(${esc(m.email)})</span></div><span class="admin-sub">${esc(m.created_at)}</span></div>
        <div style="font-weight:500;margin-block:0.35rem;">${esc(m.subject || 'Portfolio inquiry')}</div>
        <p style="color:var(--text-secondary);font-size:0.92rem;line-height:1.6;">${esc(m.message)}</p>
        <div style="margin-top:0.75rem;display:flex;gap:0.5rem;">
          <a class="btn btn-outline btn-sm" href="mailto:${esc(m.email)}">Reply by Email</a>
          <button class="btn-danger" data-del-msg="${m.id}" type="button">Delete</button>
        </div>
      </div>`).join('')}</div>`;
  }

  function renderGallery() {
    const years = [...new Set(state.gallery.map(g => (g.takenDate || g.createdAt || '').slice(0, 4)).filter(Boolean))].sort().reverse();
    const filtered = state.gallery.filter(g => {
      const y = (g.takenDate || g.createdAt || '').slice(0, 4);
      const matchY = state.galleryYear === 'all' || y === state.galleryYear;
      const q = state.gallerySearch.trim().toLowerCase();
      const txt = `${g.caption?.en || ''} ${g.caption?.de || ''} ${g.caption?.bn || ''} ${g.location || ''}`.toLowerCase();
      return matchY && (!q || txt.includes(q));
    });

    const queueHtml = state.uploadQueue.map((q, idx) => `
      <div class="cms-queue-item">
        <img src="${esc(q.previewUrl)}" alt="Preview" />
        <div style="flex:1;min-width:220px;">
          <div style="display:flex;justify-content:space-between;align-items:center;gap:0.5rem;margin-bottom:0.5rem;">
            <strong>${idx === 0 ? 'Cover Photo' : `Photo ${idx + 1}`}</strong>
            <div style="display:flex;gap:0.35rem;">
              ${idx > 0 ? `<button class="btn btn-outline btn-sm" data-q-up="${idx}" type="button">↑</button>` : ''}
              <button class="btn-danger" data-q-rem="${idx}" type="button">Remove</button>
            </div>
          </div>
          ${q.exifNote ? `<p class="admin-sub" style="color:var(--accent-warm);margin-bottom:0.5rem;">${esc(q.exifNote)}</p>` : ''}
          <div class="field-row">
            <div class="field"><label>Date</label><input type="date" data-q-field="date" data-qi="${idx}" value="${esc(q.date)}" /></div>
            <div class="field"><label>Location</label><input type="text" data-q-field="location" data-qi="${idx}" value="${esc(q.location)}" placeholder="e.g. Dhaka, Bangladesh" /></div>
          </div>
          <div class="field-row">
            <div class="field"><label>Caption (English)</label><input type="text" data-q-field="capEn" data-qi="${idx}" value="${esc(q.capEn)}" placeholder="English caption" /></div>
            <div class="field"><label>Caption (German)</label><input type="text" data-q-field="capDe" data-qi="${idx}" value="${esc(q.capDe)}" placeholder="Deutsche Bildunterschrift" /></div>
          </div>
          <div class="field"><label>Caption (Bengali)</label><input type="text" data-q-field="capBn" data-qi="${idx}" value="${esc(q.capBn)}" placeholder="বাংলা ক্যাপশন" /></div>
        </div>
      </div>`).join('');

    const cards = filtered.map(item => `
      <div class="admin-gallery-card">
        <img src="${esc(item.thumbUrl || item.url)}" alt="${esc(item.alt?.en || item.caption?.en || 'Gallery photo')}" />
        <div class="admin-gallery-meta">
          <strong>${esc(item.caption?.en || item.caption?.de || item.caption?.bn || 'Untitled')}</strong>
          <span class="admin-sub">${esc([item.takenDate, item.location].filter(Boolean).join(' · ') || 'No date/location')}</span>
          <span class="admin-sub">${item.published ? 'Published' : 'Hidden'} · EN:${item.caption?.en ? '✓' : '–'} DE:${item.caption?.de ? '✓' : '–'} BN:${item.caption?.bn ? '✓' : '–'}</span>
          <div style="display:flex;gap:0.35rem;flex-wrap:wrap;margin-top:0.35rem;">
            <button class="btn btn-outline btn-sm" data-g-edit="${esc(item.id)}" type="button">Edit</button>
            <button class="btn btn-outline btn-sm" data-toggle-pub="${esc(item.id)}" data-pub="${item.published ? '0' : '1'}" type="button">${item.published ? 'Hide' : 'Publish'}</button>
            <button class="btn-danger" data-del-gallery="${esc(item.id)}" type="button">Delete</button>
          </div>
        </div>
      </div>`).join('');

    return `
      <div class="admin-panel">
        <h2>Upload Photos (Live Preview · 3 Languages · Auto WebP)</h2>
        <p class="admin-sub" style="margin-bottom:1rem;">Select one or multiple JPG, PNG, or WebP images. EXIF date is read locally (never uploaded to third parties) and stripped from public files.</p>
        <div style="display:flex;gap:0.75rem;flex-wrap:wrap;align-items:center;margin-bottom:1rem;">
          <input id="g-files" type="file" accept="image/jpeg,image/png,image/webp" multiple />
          ${state.uploadQueue.length ? `<button class="btn btn-primary btn-sm" id="g-upload-all" type="button">Upload ${state.uploadQueue.length} Photo(s)</button><button class="btn btn-outline btn-sm" id="g-clear-q" type="button">Cancel Queue</button>` : ''}
          <span class="admin-msg" id="upload-msg"></span>
        </div>
        ${queueHtml}
      </div>
      <div class="admin-panel">
        <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:0.75rem;margin-bottom:1rem;">
          <h2 style="margin:0;">Your Gallery (${filtered.length})</h2>
          <div style="display:flex;gap:0.5rem;flex-wrap:wrap;">
            <input id="g-search" type="search" value="${esc(state.gallerySearch)}" placeholder="Search captions or location…" style="padding:0.4rem 0.7rem;background:var(--bg-canvas);border:1px solid var(--border-strong);" />
            <select id="g-year" style="padding:0.4rem 0.7rem;background:var(--bg-canvas);border:1px solid var(--border-strong);">
              <option value="all">All Years</option>
              ${years.map(y => `<option value="${esc(y)}"${state.galleryYear === y ? ' selected' : ''}>${esc(y)}</option>`).join('')}
            </select>
          </div>
        </div>
        ${state.errors.gallery ? errorBanner('gallery') : (filtered.length ? `<div class="admin-grid">${cards}</div>` : '<p class="admin-sub">No matching gallery photos.</p>')}
      </div>`;
  }

  function renderItemCollection(col, label) {
    const list = state.items[col] || [];
    const rows = list.map((it, idx) => {
      const title = it.data?.title?.en || it.data?.question?.en || it.data?.title?.de || 'Untitled';
      const sub = it.data?.issuer || it.data?.institution || it.data?.organization || it.data?.category || it.data?.code || '';
      return `<div class="admin-list-row">
        <div><strong>${esc(title)}</strong> ${it.published ? '' : '<span class="admin-pill">Hidden</span>'}<br><span class="admin-sub">${esc(sub)}</span></div>
        <div style="display:flex;gap:0.35rem;flex-wrap:wrap;">
          ${idx > 0 ? `<button class="btn btn-outline btn-sm" data-item-move="${col}" data-id="${esc(it.id)}" data-dir="-1" type="button">↑</button>` : ''}
          ${idx < list.length - 1 ? `<button class="btn btn-outline btn-sm" data-item-move="${col}" data-id="${esc(it.id)}" data-dir="1" type="button">↓</button>` : ''}
          <button class="btn btn-outline btn-sm" data-item-edit="${col}" data-id="${esc(it.id)}" type="button">Edit</button>
          <button class="btn btn-outline btn-sm" data-item-pub="${col}" data-id="${esc(it.id)}" data-pub="${it.published ? '0' : '1'}" type="button">${it.published ? 'Hide' : 'Publish'}</button>
          <button class="btn-danger" data-item-del="${col}" data-id="${esc(it.id)}" type="button">Delete</button>
        </div>
      </div>`;
    }).join('');
    return `<div class="admin-panel">
      <div style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:0.75rem;margin-bottom:1rem;">
        <h2 style="margin:0;">${esc(label)} (${list.length})</h2>
        <button class="btn btn-primary btn-sm" data-item-add="${col}" type="button">+ Add ${esc(label.replace(/s$/, ''))}</button>
      </div>
      ${rows || `<p class="admin-sub">No custom ${esc(label.toLowerCase())} added yet. Your built-in verified portfolio entries remain live on the website.</p>`}
    </div>`;
  }

  function openItemForm(col, existing = null) {
    const d = existing?.data || {};
    const isQA = col === 'faq' || col === 'qa';
    const html = `<form id="cms-item-form" class="contact-form">
      ${isQA ? `
        <div class="field"><label>Category / Topic</label><input name="category" value="${esc(d.category || '')}" /></div>
        <div class="field"><label>Question (English)</label><input name="q_en" value="${esc(d.question?.en || '')}" required /></div>
        <div class="field"><label>Question (German)</label><input name="q_de" value="${esc(d.question?.de || '')}" /></div>
        <div class="field"><label>Question (Bengali)</label><input name="q_bn" value="${esc(d.question?.bn || '')}" /></div>
        <div class="field"><label>Answer (English)</label><textarea name="a_en" required>${esc(d.answer?.en || '')}</textarea></div>
        <div class="field"><label>Answer (German)</label><textarea name="a_de">${esc(d.answer?.de || '')}</textarea></div>
        <div class="field"><label>Answer (Bengali)</label><textarea name="a_bn">${esc(d.answer?.bn || '')}</textarea></div>
      ` : `
        <div class="field"><label>Title (English)</label><input name="t_en" value="${esc(d.title?.en || '')}" required /></div>
        <div class="field-row">
          <div class="field"><label>Title (German)</label><input name="t_de" value="${esc(d.title?.de || '')}" /></div>
          <div class="field"><label>Title (Bengali)</label><input name="t_bn" value="${esc(d.title?.bn || '')}" /></div>
        </div>
        ${col === 'certificates' ? `
          <div class="field-row">
            <div class="field"><label>Issuing Organization</label><input name="issuer" value="${esc(d.issuer || '')}" required /></div>
            <div class="field"><label>Issue Date</label><input name="date" type="date" value="${esc(d.date || '')}" /></div>
          </div>
          <div class="field-row">
            <div class="field"><label>Credential ID (optional)</label><input name="credentialId" value="${esc(d.credentialId || '')}" /></div>
            <div class="field"><label>Verification URL (https://)</label><input name="url" type="url" value="${esc(d.url || '')}" placeholder="https://..." /></div>
          </div>` : ''}
        ${col === 'qualifications' ? `
          <div class="field-row">
            <div class="field"><label>Institution</label><input name="institution" value="${esc(d.institution || '')}" required /></div>
            <div class="field"><label>Location</label><input name="location" value="${esc(d.location || '')}" /></div>
          </div>
          <div class="field-row">
            <div class="field"><label>Start Date</label><input name="startDate" value="${esc(d.startDate || '')}" placeholder="2021" /></div>
            <div class="field"><label>End Date (or Ongoing)</label><input name="endDate" value="${esc(d.endDate || '')}" placeholder="2025" /></div>
          </div>
          <div class="field"><label>Credential Type</label><input name="credentialType" value="${esc(d.credentialType || '')}" placeholder="Diploma / Certificate" /></div>
          <div class="field"><label>Verification URL (optional)</label><input name="url" type="url" value="${esc(d.url || '')}" /></div>` : ''}
        ${col === 'experience' ? `
          <div class="field-row"><div class="field"><label>Organization</label><input name="organization" value="${esc(d.organization || '')}" required /></div><div class="field"><label>Period (EN)</label><input name="p_en" value="${esc(d.period?.en || '')}" /></div></div>` : ''}
        ${col === 'skills' ? `
          <div class="field-row"><div class="field"><label>Code (e.g. A)</label><input name="code" value="${esc(d.code || '')}" /></div><div class="field"><label>Items (comma separated, EN)</label><input name="i_en" value="${esc(d.items?.en || '')}" /></div></div>` : ''}
        ${col === 'projects' ? `
          <div class="field-row"><div class="field"><label>Live URL (optional)</label><input name="liveUrl" type="url" value="${esc(d.liveUrl || '')}" /></div><div class="field"><label>Repository URL (optional)</label><input name="repoUrl" type="url" value="${esc(d.repoUrl || '')}" /></div></div>` : ''}
        <div class="field"><label>Description (English)</label><textarea name="d_en">${esc(d.description?.en || '')}</textarea></div>
        <div class="field-row">
          <div class="field"><label>Description (German)</label><textarea name="d_de">${esc(d.description?.de || '')}</textarea></div>
          <div class="field"><label>Description (Bengali)</label><textarea name="d_bn">${esc(d.description?.bn || '')}</textarea></div>
        </div>
        ${(col === 'certificates' || col === 'qualifications') ? `<div class="field"><label>Optional Image (auto WebP)</label><input type="file" name="assetFile" accept="image/jpeg,image/png,image/webp" /></div>` : ''}
      `}
      <div style="display:flex;gap:0.75rem;justify-content:flex-end;">
        <button class="btn btn-outline btn-sm" type="button" id="item-cancel">Cancel</button>
        <button class="btn btn-primary btn-sm" type="submit">${existing ? 'Save Changes' : 'Add Entry'}</button>
      </div>
    </form>`;

    openModal(existing ? `Edit ${col}` : `Add ${col}`, html, (wrap, close) => {
      wrap.querySelector('#item-cancel').addEventListener('click', close);
      wrap.querySelector('#cms-item-form').addEventListener('submit', async (e) => {
        e.preventDefault();
        const f = e.target;
        let imageUrl = d.imageUrl || '';
        const assetFile = f.assetFile?.files?.[0];
        if (assetFile) {
          const webp = await convertToWebP(assetFile, 1400, 0.84);
          const fd = new FormData();
          fd.append('image', webp);
          const up = await api('/api/admin/media/upload', { method: 'POST', body: fd });
          imageUrl = up.url;
        }
        const payload = isQA ? {
          category: f.category.value.trim(),
          question: { en: f.q_en.value.trim(), de: f.q_de.value.trim(), bn: f.q_bn.value.trim() },
          answer: { en: f.a_en.value.trim(), de: f.a_de.value.trim(), bn: f.a_bn.value.trim() }
        } : {
          title: { en: f.t_en.value.trim(), de: f.t_de.value.trim(), bn: f.t_bn.value.trim() },
          description: { en: f.d_en.value.trim(), de: f.d_de.value.trim(), bn: f.d_bn.value.trim() },
          url: f.url?.value.trim() || '',
          imageUrl,
          issuer: f.issuer?.value.trim() || '',
          date: f.date?.value || '',
          credentialId: f.credentialId?.value.trim() || '',
          institution: f.institution?.value.trim() || '',
          location: f.location?.value.trim() || '',
          startDate: f.startDate?.value.trim() || '',
          endDate: f.endDate?.value.trim() || '',
          credentialType: f.credentialType?.value.trim() || '',
          organization: f.organization?.value.trim() || '',
          period: { en: f.p_en?.value.trim() || '', de: '', bn: '' },
          code: f.code?.value.trim() || '',
          items: { en: f.i_en?.value.trim() || '', de: '', bn: '' },
          liveUrl: f.liveUrl?.value.trim() || '',
          repoUrl: f.repoUrl?.value.trim() || ''
        };
        if (existing) {
          await api(`/api/admin/items/${col}/${existing.id}`, { method: 'PATCH', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ data: payload }) });
          showToast('Saved changes.');
        } else {
          await api(`/api/admin/items/${col}`, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ data: payload, sortOrder: state.items[col].length }) });
          showToast('Added new entry.');
        }
        close();
        const ok = await loadAll();
        if (ok) renderShell();
      });
    });
  }

  function renderMoreContent() {
    const subs = [['projects', 'Projects'], ['skills', 'Skills'], ['experience', 'Experience'], ['faq', 'FAQ'], ['qa', 'Q&A']];
    const bar = `<div style="display:flex;flex-wrap:wrap;gap:0.45rem;margin-bottom:1.25rem;">${subs.map(([k, l]) =>
      `<button class="admin-tab${state.subCollection === k ? ' active' : ''}" data-sub="${k}" type="button">${l}</button>`
    ).join('')}</div>`;
    const activeLabel = subs.find(s => s[0] === state.subCollection)?.[1] || 'Items';
    return bar + renderItemCollection(state.subCollection, activeLabel);
  }

  function renderActivity() {
    if (state.errors.activity) return `<div class="admin-panel"><h2>Recent Activity</h2>${errorBanner('activity')}</div>`;
    const rows = state.activity.slice(0, 40).map(a => `<div class="admin-list-row"><div><strong>${esc(friendlyAction(a.action))}</strong></div><span class="admin-sub">${esc(a.created_at)}</span></div>`).join('');
    return `<div class="admin-panel"><h2>Recent Activity</h2>${rows || '<p class="admin-sub">No activity recorded yet.</p>'}</div>`;
  }

  function renderPassword() {
    return `<div class="admin-panel"><h2>Change Password</h2><p class="admin-sub" style="margin-bottom:1.25rem;">Minimum 12 characters. Signs out other active sessions.</p>
      <form id="pw-form" class="contact-form" style="max-width:420px;">
        <div class="field"><label for="pw-cur">Current Password</label><input id="pw-cur" name="currentPassword" type="password" required /></div>
        <div class="field"><label for="pw-new">New Password</label><input id="pw-new" name="newPassword" type="password" minlength="12" required /></div>
        <div style="display:flex;gap:1rem;align-items:center;"><button class="btn btn-primary btn-sm" type="submit">Save New Password</button><span class="admin-msg" id="pw-msg"></span></div>
      </form></div>`;
  }

  function renderShell() {
    const content = state.tab === 'overview' ? renderOverview()
      : state.tab === 'messages' ? renderMessages()
      : state.tab === 'gallery' ? renderGallery()
      : state.tab === 'certificates' ? renderItemCollection('certificates', 'Certificates')
      : state.tab === 'qualifications' ? renderItemCollection('qualifications', 'Qualifications')
      : state.tab === 'content' ? renderMoreContent()
      : state.tab === 'activity' ? renderActivity()
      : renderPassword();

    root.innerHTML = `
      <div class="admin-shell">
        <header class="admin-topbar">
          <div style="display:flex;align-items:center;gap:0.65rem;"><strong>Portfolio Admin</strong><span class="admin-pill">Signed In</span></div>
          <div style="display:flex;gap:0.6rem;align-items:center;">
            <a class="btn btn-outline btn-sm" href="/" target="_blank" rel="noopener">View Website ↗</a>
            <button class="btn btn-outline btn-sm" id="logout-btn" type="button">Sign Out</button>
          </div>
        </header>
        <nav class="admin-nav" aria-label="Admin navigation">
          ${[['overview','Overview'],['messages',`Messages (${state.messages.length})`],['gallery',`Gallery (${state.gallery.length})`],['certificates','Certificates'],['qualifications','Qualifications'],['content','More Content'],['activity','Activity'],['password','Password']].map(
            ([k, label]) => `<button class="admin-tab${state.tab === k ? ' active' : ''}" data-tab="${k}" type="button">${esc(label)}</button>`
          ).join('')}
        </nav>
        <main class="admin-main">${content}</main>
        <div id="admin-toast" class="admin-toast" role="status" aria-live="polite"></div>
      </div>`;

    document.getElementById('logout-btn').addEventListener('click', async () => {
      try { await api('/api/admin/auth/logout', { method: 'POST' }); } catch (_) {}
      clearAuth();
      renderLogin();
    });
    root.querySelectorAll('[data-tab]').forEach(b => b.addEventListener('click', () => { state.tab = b.getAttribute('data-tab'); renderShell(); }));
    root.querySelectorAll('[data-goto]').forEach(b => b.addEventListener('click', () => { state.tab = b.getAttribute('data-goto'); renderShell(); }));
    root.querySelectorAll('[data-sub]').forEach(b => b.addEventListener('click', () => { state.subCollection = b.getAttribute('data-sub'); renderShell(); }));
    root.querySelectorAll('[data-retry-load]').forEach(b => b.addEventListener('click', async () => { const ok = await loadAll(); if (ok) renderShell(); }));

    root.querySelectorAll('[data-del-msg]').forEach(b => b.addEventListener('click', () => {
      confirmDialog('Delete Message', 'Permanently delete this message from your inbox?', async () => {
        await api(`/api/admin/messages/${encodeURIComponent(b.getAttribute('data-del-msg'))}`, { method: 'DELETE' });
        showToast('Message deleted.');
        const ok = await loadAll(); if (ok) renderShell();
      });
    }));

    // Gallery multi-file queue + EXIF
    const gFiles = document.getElementById('g-files');
    if (gFiles) {
      gFiles.addEventListener('change', async () => {
        for (const file of [...gFiles.files]) {
          const exif = await readExifMeta(file);
          state.uploadQueue.push({
            file,
            previewUrl: URL.createObjectURL(file),
            date: exif.date,
            location: '',
            exifNote: exif.date ? `Capture date detected locally: ${exif.date}. ${exif.gps}` : (exif.gps || 'No EXIF date found — enter date & location manually if desired.'),
            capEn: '', capDe: '', capBn: ''
          });
        }
        renderShell();
      });
    }
    root.querySelectorAll('[data-q-field]').forEach(inp => {
      inp.addEventListener('input', () => {
        const q = state.uploadQueue[Number(inp.getAttribute('data-qi'))];
        if (q) q[inp.getAttribute('data-q-field')] = inp.value;
      });
    });
    root.querySelectorAll('[data-q-rem]').forEach(b => b.addEventListener('click', () => {
      const i = Number(b.getAttribute('data-q-rem'));
      URL.revokeObjectURL(state.uploadQueue[i].previewUrl);
      state.uploadQueue.splice(i, 1);
      renderShell();
    }));
    root.querySelectorAll('[data-q-up]').forEach(b => b.addEventListener('click', () => {
      const i = Number(b.getAttribute('data-q-up'));
      if (i > 0) [state.uploadQueue[i - 1], state.uploadQueue[i]] = [state.uploadQueue[i], state.uploadQueue[i - 1]];
      renderShell();
    }));
    const clearBtn = document.getElementById('g-clear-q');
    if (clearBtn) clearBtn.addEventListener('click', () => {
      state.uploadQueue.forEach(q => URL.revokeObjectURL(q.previewUrl));
      state.uploadQueue = [];
      renderShell();
    });
    const upAll = document.getElementById('g-upload-all');
    if (upAll) upAll.addEventListener('click', async () => {
      const msg = document.getElementById('upload-msg');
      upAll.disabled = true;
      for (let i = 0; i < state.uploadQueue.length; i++) {
        const q = state.uploadQueue[i];
        msg.textContent = `Uploading ${i + 1} of ${state.uploadQueue.length}…`;
        const webp = await convertToWebP(q.file, 1600, 0.84);
        const fd = new FormData();
        fd.append('image', webp);
        fd.append('caption_en', q.capEn.trim());
        fd.append('caption_de', q.capDe.trim());
        fd.append('caption_bn', q.capBn.trim());
        fd.append('alt_en', q.capEn.trim());
        fd.append('alt_de', q.capDe.trim());
        fd.append('alt_bn', q.capBn.trim());
        fd.append('taken_date', q.date || '');
        fd.append('location', q.location.trim());
        fd.append('sort_order', String(i));
        await api('/api/admin/gallery/upload', { method: 'POST', body: fd });
        URL.revokeObjectURL(q.previewUrl);
      }
      state.uploadQueue = [];
      showToast('Uploaded photos successfully.');
      const ok = await loadAll(); if (ok) renderShell();
    });

    const gSearch = document.getElementById('g-search');
    if (gSearch) gSearch.addEventListener('input', () => { state.gallerySearch = gSearch.value; renderShell(); });
    const gYear = document.getElementById('g-year');
    if (gYear) gYear.addEventListener('change', () => { state.galleryYear = gYear.value; renderShell(); });

    root.querySelectorAll('[data-g-edit]').forEach(b => b.addEventListener('click', () => {
      const item = state.gallery.find(x => x.id === b.getAttribute('data-g-edit'));
      if (!item) return;
      openModal('Edit Gallery Photo', `<form id="g-edit-form" class="contact-form">
        <img src="${esc(item.url)}" alt="" style="max-height:240px;object-fit:contain;border:1px solid var(--border-hairline);background:#0d0e11;margin-bottom:1rem;" />
        <div class="field-row"><div class="field"><label>Date</label><input name="takenDate" type="date" value="${esc(item.takenDate || '')}" /></div><div class="field"><label>Location</label><input name="location" value="${esc(item.location || '')}" /></div></div>
        <div class="field"><label>Caption (English)</label><input name="capEn" value="${esc(item.caption?.en || '')}" /></div>
        <div class="field"><label>Caption (German)</label><input name="capDe" value="${esc(item.caption?.de || '')}" /></div>
        <div class="field"><label>Caption (Bengali)</label><input name="capBn" value="${esc(item.caption?.bn || '')}" /></div>
        <div style="display:flex;gap:0.75rem;justify-content:flex-end;"><button class="btn btn-outline btn-sm" type="button" id="ge-cancel">Cancel</button><button class="btn btn-primary btn-sm" type="submit">Save Changes</button></div>
      </form>`, (wrap, close) => {
        wrap.querySelector('#ge-cancel').addEventListener('click', close);
        wrap.querySelector('#g-edit-form').addEventListener('submit', async (e) => {
          e.preventDefault();
          const f = e.target;
          await api(`/api/admin/gallery/${encodeURIComponent(item.id)}`, {
            method: 'PATCH',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
              takenDate: f.takenDate.value,
              location: f.location.value.trim(),
              caption: { en: f.capEn.value.trim(), de: f.capDe.value.trim(), bn: f.capBn.value.trim() },
              alt: { en: f.capEn.value.trim(), de: f.capDe.value.trim(), bn: f.capBn.value.trim() }
            })
          });
          showToast('Photo updated.');
          close();
          const ok = await loadAll(); if (ok) renderShell();
        });
      });
    }));

    root.querySelectorAll('[data-toggle-pub]').forEach(b => b.addEventListener('click', async () => {
      await api(`/api/admin/gallery/${encodeURIComponent(b.getAttribute('data-toggle-pub'))}`, {
        method: 'PATCH', headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ published: b.getAttribute('data-pub') === '1' })
      });
      const ok = await loadAll(); if (ok) renderShell();
    }));

    root.querySelectorAll('[data-del-gallery]').forEach(b => b.addEventListener('click', () => {
      confirmDialog('Delete Photo', 'Remove this photo from your Gallery permanently?', async () => {
        await api(`/api/admin/gallery/${encodeURIComponent(b.getAttribute('data-del-gallery'))}`, { method: 'DELETE' });
        showToast('Photo deleted.');
        const ok = await loadAll(); if (ok) renderShell();
      });
    }));

    // Unified CMS Item actions
    root.querySelectorAll('[data-item-add]').forEach(b => b.addEventListener('click', () => openItemForm(b.getAttribute('data-item-add'))));
    root.querySelectorAll('[data-item-edit]').forEach(b => b.addEventListener('click', () => {
      const col = b.getAttribute('data-item-edit');
      const it = state.items[col].find(x => x.id === b.getAttribute('data-id'));
      if (it) openItemForm(col, it);
    }));
    root.querySelectorAll('[data-item-pub]').forEach(b => b.addEventListener('click', async () => {
      const col = b.getAttribute('data-item-pub');
      await api(`/api/admin/items/${col}/${b.getAttribute('data-id')}`, { method: 'PATCH', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ published: b.getAttribute('data-pub') === '1' }) });
      const ok = await loadAll(); if (ok) renderShell();
    }));
    root.querySelectorAll('[data-item-del]').forEach(b => b.addEventListener('click', () => {
      const col = b.getAttribute('data-item-del');
      const id = b.getAttribute('data-id');
      confirmDialog('Delete Entry', 'Permanently delete this entry?', async () => {
        await api(`/api/admin/items/${col}/${id}`, { method: 'DELETE' });
        showToast('Entry deleted.');
        const ok = await loadAll(); if (ok) renderShell();
      });
    }));
    root.querySelectorAll('[data-item-move]').forEach(b => b.addEventListener('click', async () => {
      const col = b.getAttribute('data-item-move');
      const id = b.getAttribute('data-id');
      const dir = Number(b.getAttribute('data-dir'));
      const arr = [...state.items[col]];
      const i = arr.findIndex(x => x.id === id);
      const j = i + dir;
      if (i < 0 || j < 0 || j >= arr.length) return;
      [arr[i], arr[j]] = [arr[j], arr[i]];
      await api(`/api/admin/items/${col}/reorder`, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ ids: arr.map(x => x.id) }) });
      const ok = await loadAll(); if (ok) renderShell();
    }));

    const pwForm = document.getElementById('pw-form');
    if (pwForm) {
      pwForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        const msg = document.getElementById('pw-msg');
        try {
          await api('/api/admin/auth/password', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ currentPassword: pwForm.currentPassword.value, newPassword: pwForm.newPassword.value }) });
          msg.textContent = 'Password updated successfully.';
          pwForm.reset();
        } catch (err) { msg.textContent = err.message; }
      });
    }
  }

  async function init() {
    if (!state.sessionToken) { renderLogin(); return; }
    try {
      const me = await api('/api/admin/me');
      state.signedIn = true;
      saveAuth(state.sessionToken, me.csrfToken);
      const ok = await loadAll();
      if (ok) renderShell();
    } catch (_) {
      clearAuth();
      renderLogin();
    }
  }
  init();
})();
