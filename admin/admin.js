/* Portfolio Admin Panel — Simple, Human-Friendly & Secure
   Dual Cookie + Bearer Session · CSRF Protected · Automatic WebP Photo Optimization
   Zero exposed email addresses · Zero technical jargon */
(function () {
  'use strict';

  const root = document.getElementById('admin-app');
  const apiBase = document.body.getAttribute('data-api-base') || '';
  const TOKEN_KEY = 'shovo_admin_token';
  const CSRF_KEY = 'shovo_admin_csrf';

  let state = {
    signedIn: false,
    csrfToken: sessionStorage.getItem(CSRF_KEY) || '',
    sessionToken: sessionStorage.getItem(TOKEN_KEY) || '',
    tab: 'overview',
    gallery: [],
    messages: [],
    activity: [],
    errors: { messages: null, gallery: null, activity: null }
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

  function friendlyAction(code) {
    const map = {
      login_success: 'Signed in',
      login_failed: 'Failed sign-in attempt',
      logout: 'Signed out',
      password_changed: 'Password updated',
      gallery_upload: 'Uploaded a photo',
      gallery_update: 'Updated a photo',
      gallery_delete: 'Deleted a photo',
      message_delete: 'Deleted a message',
      cms_update: 'Updated site content'
    };
    return map[code] || code;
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
    return new File([blob], file.name.replace(/\.[^.]+$/, '') + '.webp', { type: 'image/webp' });
  }

  function renderLogin(errMsg = '') {
    root.innerHTML = `
      <div class="admin-login-wrap">
        <div class="admin-card">
          <span class="eyebrow" style="margin-bottom:0.75rem;">Private Area</span>
          <h1>Admin Sign In</h1>
          <p style="color:var(--text-secondary);font-size:0.9rem;margin-bottom:1.5rem;">Enter your Admin ID and password to manage messages and photos.</p>
          <form id="login-form" class="contact-form">
            <div class="field">
              <label for="a-user">Admin ID</label>
              <input id="a-user" name="username" type="text" autocomplete="username" placeholder="Enter your Admin ID" required />
            </div>
            <div class="field">
              <label for="a-pass">Password</label>
              <input id="a-pass" name="password" type="password" autocomplete="current-password" placeholder="Enter your password" required />
            </div>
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
          body: JSON.stringify({
            username: e.target.username.value.trim(),
            password: e.target.password.value
          })
        });
        state.signedIn = true;
        saveAuth(res.sessionToken, res.csrfToken);
        const ok = await loadAll();
        if (ok) renderShell();
      } catch (err) {
        if (!err.isAuth) msg.textContent = err.message || 'Sign-in failed. Please check your ID and password.';
      } finally {
        btn.disabled = false;
      }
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
      if (r.status === 'rejected' && r.reason && r.reason.isAuth) {
        return false; // 401 already cleared auth and rendered login screen
      }
    }
    if (m.status === 'fulfilled') state.messages = m.value.items || [];
    else { state.messages = []; state.errors.messages = m.reason?.message || 'Unable to load messages.'; }
    if (g.status === 'fulfilled') state.gallery = g.value.items || [];
    else { state.gallery = []; state.errors.gallery = g.reason?.message || 'Unable to load photos.'; }
    if (a.status === 'fulfilled') state.activity = a.value.items || [];
    else { state.activity = []; state.errors.activity = a.reason?.message || 'Unable to load activity.'; }
    return true;
  }

  function errorBanner(key) {
    if (!state.errors[key]) return '';
    return `<div class="admin-alert" role="alert">Connection error: ${esc(state.errors[key])} <button class="btn btn-outline btn-sm" data-retry-load type="button" style="margin-left:0.65rem;">Retry</button></div>`;
  }

  function renderOverview() {
    const anyErr = state.errors.messages || state.errors.gallery || state.errors.activity;
    const errTop = anyErr ? `<div class="admin-alert" role="alert">Some data could not be loaded from the server. <button class="btn btn-outline btn-sm" data-retry-load type="button" style="margin-left:0.65rem;">Retry</button></div>` : '';
    const recentMsgs = state.messages.slice(0, 3).map(m => `
      <div class="admin-list-row">
        <div><strong>${esc(m.name)}</strong> — ${esc(m.subject || 'New inquiry')}<br><span class="admin-sub">${esc(m.created_at)}</span></div>
        <button class="btn btn-outline btn-sm" data-goto="messages" type="button">Open</button>
      </div>`).join('');

    return `
      ${errTop}
      <div class="admin-stats">
        <div class="admin-stat"><span>Messages</span><strong>${state.errors.messages ? '!' : state.messages.length}</strong><button class="btn btn-outline btn-sm" data-goto="messages" type="button">View Inbox →</button></div>
        <div class="admin-stat"><span>Photos</span><strong>${state.errors.gallery ? '!' : state.gallery.length}</strong><button class="btn btn-outline btn-sm" data-goto="photos" type="button">Manage Photos →</button></div>
        <div class="admin-stat"><span>Recent Activity</span><strong>${state.errors.activity ? '!' : state.activity.length}</strong><button class="btn btn-outline btn-sm" data-goto="activity" type="button">View Log →</button></div>
      </div>
      <div class="admin-panel">
        <h2>Latest Messages</h2>
        ${state.errors.messages ? errorBanner('messages') : (recentMsgs || '<p class="admin-sub">No messages yet. New messages from your Contact and Q&amp;A forms will appear here automatically.</p>')}
      </div>
      <div class="admin-panel">
        <h2>How to Use This Panel</h2>
        <ul class="admin-help">
          <li><strong>Messages:</strong> Read and delete inquiries sent from your website's Contact or Q&amp;A forms.</li>
          <li><strong>Photos:</strong> Upload travel or documentary photos. They are automatically compressed to fast WebP and shown in your Photography gallery.</li>
          <li><strong>Activity:</strong> See recent sign-ins and changes in plain English.</li>
          <li><strong>Password:</strong> Change your Admin password anytime.</li>
        </ul>
      </div>`;
  }

  function renderMessages() {
    if (state.errors.messages) return `<div class="admin-panel"><h2>Inbox</h2>${errorBanner('messages')}</div>`;
    if (!state.messages.length) {
      return `<div class="admin-panel"><h2>Inbox</h2><p class="admin-sub">Your inbox is empty.</p></div>`;
    }
    const rows = state.messages.map(m => `
      <div class="admin-msg-card">
        <div class="admin-msg-head">
          <div><strong>${esc(m.name)}</strong> <span class="admin-sub">(${esc(m.email)})</span></div>
          <span class="admin-sub">${esc(m.created_at)}</span>
        </div>
        <div style="font-weight:500;margin-block:0.35rem;">${esc(m.subject || 'Portfolio inquiry')}</div>
        <p style="color:var(--text-secondary);font-size:0.92rem;line-height:1.6;">${esc(m.message)}</p>
        <div style="margin-top:0.75rem;display:flex;gap:0.5rem;">
          <a class="btn btn-outline btn-sm" href="mailto:${esc(m.email)}">Reply by Email</a>
          <button class="btn-danger" data-del-msg="${m.id}" type="button">Delete</button>
        </div>
      </div>`).join('');
    return `<div class="admin-panel"><h2>Inbox (${state.messages.length})</h2>${rows}</div>`;
  }

  function renderPhotos() {
    const cards = state.gallery.map(item => `
      <div class="admin-gallery-card">
        <img src="${esc(item.thumbUrl || item.url)}" alt="${esc(item.alt?.en || 'Gallery photo')}" />
        <div class="admin-gallery-meta">
          <strong>${esc(item.caption?.en || 'Untitled photo')}</strong>
          <span class="admin-sub">${item.published ? 'Visible on site' : 'Hidden from site'}</span>
          <div style="display:flex;gap:0.4rem;flex-wrap:wrap;margin-top:0.35rem;">
            <button class="btn btn-outline btn-sm" data-toggle-pub="${esc(item.id)}" data-pub="${item.published ? '0' : '1'}" type="button">${item.published ? 'Hide' : 'Show'}</button>
            <button class="btn-danger" data-del-gallery="${esc(item.id)}" type="button">Delete</button>
          </div>
        </div>
      </div>`).join('');

    return `
      <div class="admin-panel">
        <h2>Add a Photo</h2>
        <p class="admin-sub" style="margin-bottom:1.1rem;">Choose any JPG, PNG, or WebP photo. It is automatically resized and optimized before uploading.</p>
        <form id="upload-form" class="contact-form" style="max-width:600px;">
          <div class="field">
            <label for="g-file">Select Photo</label>
            <input id="g-file" name="image" type="file" accept="image/jpeg,image/png,image/webp" required />
          </div>
          <div class="field">
            <label for="g-cap">Short Title / Caption</label>
            <input id="g-cap" name="caption_en" type="text" placeholder="e.g. Evening in Dhaka" required />
          </div>
          <div style="display:flex;gap:1rem;align-items:center;flex-wrap:wrap;">
            <button class="btn btn-primary btn-sm" type="submit">Upload Photo</button>
            <span class="admin-msg" id="upload-msg"></span>
          </div>
        </form>
      </div>
      <div class="admin-panel">
        <h2>Your Gallery (${state.errors.gallery ? '!' : state.gallery.length})</h2>
        ${state.errors.gallery ? errorBanner('gallery') : (state.gallery.length ? `<div class="admin-grid">${cards}</div>` : '<p class="admin-sub">No photos uploaded yet.</p>')}
      </div>`;
  }

  function renderActivity() {
    if (state.errors.activity) return `<div class="admin-panel"><h2>Recent Activity</h2>${errorBanner('activity')}</div>`;
    const rows = state.activity.slice(0, 40).map(a => `
      <div class="admin-list-row">
        <div><strong>${esc(friendlyAction(a.action))}</strong></div>
        <span class="admin-sub">${esc(a.created_at)}</span>
      </div>`).join('');
    return `<div class="admin-panel"><h2>Recent Activity</h2>${rows || '<p class="admin-sub">No activity recorded yet.</p>'}</div>`;
  }

  function renderPassword() {
    return `
      <div class="admin-panel">
        <h2>Change Password</h2>
        <p class="admin-sub" style="margin-bottom:1.25rem;">Use at least 12 characters. Changing your password signs out any other open sessions.</p>
        <form id="pw-form" class="contact-form" style="max-width:420px;">
          <div class="field"><label for="pw-cur">Current Password</label><input id="pw-cur" name="currentPassword" type="password" required /></div>
          <div class="field"><label for="pw-new">New Password</label><input id="pw-new" name="newPassword" type="password" minlength="12" required /></div>
          <div style="display:flex;gap:1rem;align-items:center;">
            <button class="btn btn-primary btn-sm" type="submit">Save New Password</button>
            <span class="admin-msg" id="pw-msg"></span>
          </div>
        </form>
      </div>`;
  }

  function renderShell() {
    const content = state.tab === 'overview' ? renderOverview()
      : state.tab === 'messages' ? renderMessages()
      : state.tab === 'photos' ? renderPhotos()
      : state.tab === 'activity' ? renderActivity()
      : renderPassword();

    root.innerHTML = `
      <div class="admin-shell">
        <header class="admin-topbar">
          <div style="display:flex;align-items:center;gap:0.65rem;">
            <strong>Portfolio Admin</strong>
            <span class="admin-pill">Signed In</span>
          </div>
          <div style="display:flex;gap:0.6rem;align-items:center;">
            <a class="btn btn-outline btn-sm" href="/" target="_blank" rel="noopener">View Website ↗</a>
            <button class="btn btn-outline btn-sm" id="logout-btn" type="button">Sign Out</button>
          </div>
        </header>
        <nav class="admin-nav" aria-label="Admin navigation">
          ${[['overview','Overview'],['messages',`Messages (${state.messages.length})`],['photos',`Photos (${state.gallery.length})`],['activity','Activity'],['password','Password']].map(
            ([k, label]) => `<button class="admin-tab${state.tab === k ? ' active' : ''}" data-tab="${k}" type="button">${esc(label)}</button>`
          ).join('')}
        </nav>
        <main class="admin-main">${content}</main>
      </div>`;

    document.getElementById('logout-btn').addEventListener('click', async () => {
      try { await api('/api/admin/auth/logout', { method: 'POST' }); } catch (_) {}
      clearAuth();
      renderLogin();
    });

    root.querySelectorAll('[data-retry-load]').forEach(btn => {
      btn.addEventListener('click', async () => {
        const ok = await loadAll();
        if (ok) renderShell();
      });
    });

    root.querySelectorAll('[data-tab]').forEach(btn => {
      btn.addEventListener('click', () => {
        state.tab = btn.getAttribute('data-tab');
        renderShell();
      });
    });

    root.querySelectorAll('[data-goto]').forEach(btn => {
      btn.addEventListener('click', () => {
        state.tab = btn.getAttribute('data-goto');
        renderShell();
      });
    });

    root.querySelectorAll('[data-del-msg]').forEach(btn => {
      btn.addEventListener('click', async () => {
        if (!window.confirm('Delete this message permanently?')) return;
        await api(`/api/admin/messages/${encodeURIComponent(btn.getAttribute('data-del-msg'))}`, { method: 'DELETE' });
        await loadAll();
        renderShell();
      });
    });

    const uploadForm = document.getElementById('upload-form');
    if (uploadForm) {
      uploadForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        const msg = document.getElementById('upload-msg');
        const raw = uploadForm.image.files[0];
        if (!raw) return;
        msg.textContent = 'Optimizing & uploading…';
        try {
          const webp = await convertToWebP(raw, 1600, 0.84);
          const cap = uploadForm.caption_en.value.trim();
          const fd = new FormData();
          fd.append('image', webp);
          fd.append('alt_en', cap);
          fd.append('caption_en', cap);
          fd.append('sort_order', '0');
          await api('/api/admin/gallery/upload', { method: 'POST', body: fd });
          await loadAll();
          renderShell();
        } catch (err) {
          msg.textContent = err.message;
        }
      });
    }

    root.querySelectorAll('[data-toggle-pub]').forEach(btn => {
      btn.addEventListener('click', async () => {
        const id = btn.getAttribute('data-toggle-pub');
        const published = btn.getAttribute('data-pub') === '1';
        await api(`/api/admin/gallery/${encodeURIComponent(id)}`, {
          method: 'PATCH',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ published })
        });
        await loadAll();
        renderShell();
      });
    });

    root.querySelectorAll('[data-del-gallery]').forEach(btn => {
      btn.addEventListener('click', async () => {
        if (!window.confirm('Delete this photo from your gallery?')) return;
        await api(`/api/admin/gallery/${encodeURIComponent(btn.getAttribute('data-del-gallery'))}`, { method: 'DELETE' });
        await loadAll();
        renderShell();
      });
    });

    const pwForm = document.getElementById('pw-form');
    if (pwForm) {
      pwForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        const msg = document.getElementById('pw-msg');
        try {
          await api('/api/admin/auth/password', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
              currentPassword: pwForm.currentPassword.value,
              newPassword: pwForm.newPassword.value
            })
          });
          msg.textContent = 'Password updated successfully.';
          pwForm.reset();
        } catch (err) {
          msg.textContent = err.message;
        }
      });
    }
  }

  async function init() {
    if (!state.sessionToken) {
      renderLogin();
      return;
    }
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
