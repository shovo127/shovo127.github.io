/* Portfolio Admin Panel SPA — Username/Password + HttpOnly Session + CSRF + WebP Upload */
(function () {
  'use strict';

  const root = document.getElementById('admin-app');
  const apiBase = document.body.getAttribute('data-api-base') || '';
  const TOKEN_KEY = 'shovo_admin_token';
  const CSRF_KEY = 'shovo_admin_csrf';
  let state = {
    user: null,
    csrfToken: sessionStorage.getItem(CSRF_KEY) || '',
    sessionToken: sessionStorage.getItem(TOKEN_KEY) || '',
    tab: 'gallery',
    gallery: [],
    messages: [],
    audit: [],
    cms: []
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
    state.user = null;
    saveAuth('', '');
  }

  function esc(s) {
    return String(s || '').replace(/[&<>"']/g, ch => ({
      '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'
    }[ch]));
  }

  async function api(path, opts = {}) {
    const headers = new Headers(opts.headers || {});
    if (state.sessionToken) {
      headers.set('Authorization', `Bearer ${state.sessionToken}`);
    }
    if (opts.method && opts.method !== 'GET' && state.csrfToken) {
      headers.set('X-CSRF-Token', state.csrfToken);
    }
    const res = await fetch(`${apiBase}${path}`, {
      ...opts,
      headers,
      credentials: 'include'
    });
    const data = await res.json().catch(() => ({}));
    if (!res.ok) throw new Error(data.error || `HTTP ${res.status}`);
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
    const w = Math.round(img.naturalWidth * scale);
    const h = Math.round(img.naturalHeight * scale);
    const canvas = document.createElement('canvas');
    canvas.width = w;
    canvas.height = h;
    const ctx = canvas.getContext('2d');
    ctx.drawImage(img, 0, 0, w, h);
    const blob = await new Promise(resolve => canvas.toBlob(resolve, 'image/webp', quality));
    if (!blob) return file;
    return new File([blob], file.name.replace(/\.[^.]+$/, '') + '.webp', { type: 'image/webp' });
  }

  function renderLogin(errMsg = '') {
    root.innerHTML = `
      <div class="admin-login-wrap">
        <div class="admin-card">
          <span class="eyebrow" style="margin-bottom:0.75rem;">Authorized Access</span>
          <h1>Portfolio Admin</h1>
          <p style="color:var(--text-secondary);font-size:0.9rem;margin-bottom:1.5rem;">Sign in with your administrator username and password.</p>
          <form id="login-form" class="contact-form">
            <div class="field">
              <label for="a-user">Admin ID / Email</label>
              <input id="a-user" name="username" type="text" autocomplete="username" placeholder="tshovo127@gmail.com" required />
            </div>
            <div class="field">
              <label for="a-pass">Password</label>
              <input id="a-pass" name="password" type="password" autocomplete="current-password" required />
            </div>
            <button class="btn btn-primary" type="submit">Sign In →</button>
            <div class="admin-msg" id="login-msg">${esc(errMsg)}</div>
          </form>
          <p style="margin-top:1.5rem;font-size:0.78rem;color:var(--text-muted);"><a href="/">← Return to public portfolio</a></p>
        </div>
      </div>`;
    document.getElementById('login-form').addEventListener('submit', async (e) => {
      e.preventDefault();
      const msg = document.getElementById('login-msg');
      msg.textContent = 'Signing in…';
      try {
        const res = await api('/api/admin/auth/login', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({
            username: e.target.username.value.trim(),
            password: e.target.password.value
          })
        });
        state.user = res.user;
        saveAuth(res.sessionToken, res.csrfToken);
        await loadTabData();
        renderShell();
      } catch (err) {
        msg.textContent = err.message;
      }
    });
  }

  async function loadTabData() {
    if (state.tab === 'gallery') {
      const d = await api('/api/admin/gallery');
      state.gallery = d.items || [];
    } else if (state.tab === 'messages') {
      const d = await api('/api/admin/messages');
      state.messages = d.items || [];
    } else if (state.tab === 'audit') {
      const d = await api('/api/admin/audit');
      state.audit = d.items || [];
    } else if (state.tab === 'cms') {
      const d = await api('/api/admin/cms');
      state.cms = d.items || [];
    }
  }

  function renderGallery() {
    const cards = state.gallery.map(item => `
      <div class="admin-gallery-card">
        <img src="${esc(item.thumbUrl || item.url)}" alt="${esc(item.alt?.en || '')}" />
        <div class="admin-gallery-meta">
          <strong>${esc(item.caption?.en || '(No caption)')}</strong>
          <span style="color:var(--text-muted);font-family:var(--font-mono);font-size:0.68rem;">Order: ${item.sortOrder} · ${item.published ? 'Published' : 'Hidden'}</span>
          <div style="display:flex;gap:0.4rem;flex-wrap:wrap;margin-top:0.25rem;">
            <button class="btn btn-outline btn-sm" data-toggle-pub="${esc(item.id)}" data-pub="${item.published ? '0' : '1'}">${item.published ? 'Hide' : 'Publish'}</button>
            <button class="btn-danger" data-del-gallery="${esc(item.id)}">Delete</button>
          </div>
        </div>
      </div>`).join('');

    return `
      <div class="admin-panel">
        <h2>Upload Photograph (Automatic WebP Optimization)</h2>
        <form id="upload-form" class="contact-form">
          <div class="field">
            <label for="g-file">Image (JPEG / PNG / WebP — max 10 MB)</label>
            <input id="g-file" name="image" type="file" accept="image/jpeg,image/png,image/webp" required />
          </div>
          <div class="field-row">
            <div class="field"><label for="g-alt-en">Alt Text (EN)</label><input id="g-alt-en" name="alt_en" type="text" required /></div>
            <div class="field"><label for="g-order">Sort Order</label><input id="g-order" name="sort_order" type="number" value="0" /></div>
          </div>
          <div class="field-row">
            <div class="field"><label for="g-cap-en">Caption (EN)</label><input id="g-cap-en" name="caption_en" type="text" /></div>
            <div class="field"><label for="g-cap-de">Caption (DE)</label><input id="g-cap-de" name="caption_de" type="text" /></div>
          </div>
          <div class="field"><label for="g-cap-bn">Caption (BN)</label><input id="g-cap-bn" name="caption_bn" type="text" /></div>
          <div style="display:flex;gap:1rem;align-items:center;flex-wrap:wrap;">
            <button class="btn btn-primary btn-sm" type="submit">Optimize &amp; Upload</button>
            <span class="admin-msg" id="upload-msg"></span>
          </div>
        </form>
      </div>
      <div class="admin-panel">
        <h2>Gallery Items (${state.gallery.length})</h2>
        ${state.gallery.length ? `<div class="admin-grid">${cards}</div>` : '<p style="color:var(--text-secondary);">No photographs uploaded yet.</p>'}
      </div>`;
  }

  function renderCms() {
    const existing = state.cms.map(c => `
      <div style="padding:0.75rem 0;border-bottom:1px solid var(--border-hairline);display:flex;justify-content:space-between;align-items:center;gap:1rem;">
        <div><strong>${esc(c.key)}</strong><br><span style="font-size:0.76rem;color:var(--text-muted);">Updated: ${esc(c.updatedAt)}</span></div>
        <button class="btn btn-outline btn-sm" data-edit-cms="${esc(c.key)}">Load JSON</button>
      </div>`).join('');
    return `
      <div class="admin-panel">
        <h2>Manage CMS Sections</h2>
        <p style="color:var(--text-secondary);font-size:0.88rem;margin-bottom:1rem;">Store structured JSON overrides for <code>about</code>, <code>projects</code>, <code>experience</code>, <code>education</code>, <code>certificates</code>, <code>capabilities</code>, <code>contact</code>, or <code>seo</code>.</p>
        <form id="cms-form" class="contact-form">
          <div class="field"><label for="cms-key">Section Key</label><input id="cms-key" name="key" type="text" placeholder="e.g. seo" required /></div>
          <div class="field"><label for="cms-json">Payload JSON</label><textarea id="cms-json" name="payload" style="font-family:var(--font-mono);font-size:0.82rem;min-height:200px;" placeholder='{"title":"..."}' required></textarea></div>
          <div style="display:flex;gap:1rem;align-items:center;"><button class="btn btn-primary btn-sm" type="submit">Save Section</button><span class="admin-msg" id="cms-msg"></span></div>
        </form>
      </div>
      <div class="admin-panel"><h2>Saved Sections (${state.cms.length})</h2>${existing || '<p style="color:var(--text-secondary);">Using static verified baseline until overrides are saved.</p>'}</div>`;
  }

  function renderMessages() {
    if (!state.messages.length) return `<div class="admin-panel"><h2>Contact Messages</h2><p style="color:var(--text-secondary);">No messages yet.</p></div>`;
    const rows = state.messages.map(m => `<tr>
      <td style="white-space:nowrap;">${esc(m.created_at)}</td>
      <td><strong>${esc(m.name)}</strong><br><span style="color:var(--text-muted);">${esc(m.email)}</span></td>
      <td><strong>${esc(m.subject || '—')}</strong><br>${esc(m.message)}</td>
      <td><button class="btn-danger" data-del-msg="${m.id}">Delete</button></td>
    </tr>`).join('');
    return `<div class="admin-panel"><h2>Contact Messages (${state.messages.length})</h2><div class="table-scroll"><table class="admin-table"><thead><tr><th>Date</th><th>From</th><th>Message</th><th>Action</th></tr></thead><tbody>${rows}</tbody></table></div></div>`;
  }

  function renderAudit() {
    const rows = state.audit.map(a => `<tr>
      <td style="white-space:nowrap;font-family:var(--font-mono);font-size:0.74rem;">${esc(a.created_at)}</td>
      <td>${esc(a.username || '—')}</td>
      <td><code>${esc(a.action)}</code></td>
      <td>${esc(a.entity_type || '')} ${esc(a.entity_id || '')} ${esc(a.summary || '')}</td>
    </tr>`).join('');
    return `<div class="admin-panel"><h2>Security &amp; Audit Log</h2><div class="table-scroll"><table class="admin-table"><thead><tr><th>Time</th><th>User</th><th>Action</th><th>Details</th></tr></thead><tbody>${rows || '<tr><td colspan="4">No entries.</td></tr>'}</tbody></table></div></div>`;
  }

  function renderSecurity() {
    return `<div class="admin-panel">
      <h2>Change Administrator Password</h2>
      <p style="color:var(--text-secondary);font-size:0.88rem;margin-bottom:1.25rem;">Minimum 12 characters. Changing your password revokes all other active sessions.</p>
      <form id="pw-form" class="contact-form" style="max-width:440px;">
        <div class="field"><label for="pw-cur">Current Password</label><input id="pw-cur" name="currentPassword" type="password" required /></div>
        <div class="field"><label for="pw-new">New Password</label><input id="pw-new" name="newPassword" type="password" minlength="12" required /></div>
        <div style="display:flex;gap:1rem;align-items:center;"><button class="btn btn-primary btn-sm" type="submit">Update Password</button><span class="admin-msg" id="pw-msg"></span></div>
      </form>
    </div>`;
  }

  function renderShell() {
    const mustWarn = state.user?.mustChangePassword ? `<div class="admin-alert">Security notice: Please change your initial password in the <strong>Security</strong> tab before finishing setup.</div>` : '';
    const tabHtml = state.tab === 'gallery' ? renderGallery()
      : state.tab === 'cms' ? renderCms()
      : state.tab === 'messages' ? renderMessages()
      : state.tab === 'audit' ? renderAudit()
      : renderSecurity();

    root.innerHTML = `
      <div class="admin-shell">
        <header class="admin-topbar">
          <div><strong>Portfolio Admin</strong> <span style="color:var(--text-muted);font-family:var(--font-mono);font-size:0.72rem;margin-left:0.5rem;">${esc(state.user?.username)}</span></div>
          <div style="display:flex;gap:0.6rem;align-items:center;">
            <a class="btn btn-outline btn-sm" href="/" target="_blank" rel="noopener">View Site ↗</a>
            <button class="btn btn-outline btn-sm" id="logout-btn" type="button">Logout</button>
          </div>
        </header>
        <nav class="admin-nav">
          ${[['gallery','Gallery'], ['cms','CMS Content'], ['messages','Messages'], ['audit','Audit Log'], ['security','Security']].map(
            ([k, label]) => `<button class="admin-tab${state.tab === k ? ' active' : ''}" data-tab="${k}" type="button">${label}</button>`
          ).join('')}
        </nav>
        <main class="admin-main">${mustWarn}${tabHtml}</main>
      </div>`;

    document.getElementById('logout-btn').addEventListener('click', async () => {
      try { await api('/api/admin/auth/logout', { method: 'POST' }); } catch (_) {}
      clearAuth();
      renderLogin();
    });

    root.querySelectorAll('[data-tab]').forEach(btn => {
      btn.addEventListener('click', async () => {
        state.tab = btn.getAttribute('data-tab');
        try { await loadTabData(); } catch (_) {}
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
        msg.textContent = 'Optimizing to WebP…';
        try {
          const webp = await convertToWebP(raw, 1600, 0.84);
          const fd = new FormData();
          fd.append('image', webp);
          fd.append('alt_en', uploadForm.alt_en.value.trim());
          fd.append('caption_en', uploadForm.caption_en.value.trim());
          fd.append('caption_de', uploadForm.caption_de.value.trim());
          fd.append('caption_bn', uploadForm.caption_bn.value.trim());
          fd.append('sort_order', uploadForm.sort_order.value || '0');
          await api('/api/admin/gallery/upload', { method: 'POST', body: fd });
          await loadTabData();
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
        await loadTabData();
        renderShell();
      });
    });

    root.querySelectorAll('[data-del-gallery]').forEach(btn => {
      btn.addEventListener('click', async () => {
        if (!window.confirm('Delete this photograph from the gallery and storage?')) return;
        await api(`/api/admin/gallery/${encodeURIComponent(btn.getAttribute('data-del-gallery'))}`, { method: 'DELETE' });
        await loadTabData();
        renderShell();
      });
    });

    root.querySelectorAll('[data-del-msg]').forEach(btn => {
      btn.addEventListener('click', async () => {
        if (!window.confirm('Delete this message?')) return;
        await api(`/api/admin/messages/${encodeURIComponent(btn.getAttribute('data-del-msg'))}`, { method: 'DELETE' });
        await loadTabData();
        renderShell();
      });
    });

    const cmsForm = document.getElementById('cms-form');
    if (cmsForm) {
      root.querySelectorAll('[data-edit-cms]').forEach(btn => {
        btn.addEventListener('click', () => {
          const item = state.cms.find(c => c.key === btn.getAttribute('data-edit-cms'));
          if (item) {
            cmsForm.key.value = item.key;
            cmsForm.payload.value = JSON.stringify(item.payload, null, 2);
          }
        });
      });
      cmsForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        const msg = document.getElementById('cms-msg');
        try {
          const payload = JSON.parse(cmsForm.payload.value);
          await api(`/api/admin/cms/${encodeURIComponent(cmsForm.key.value.trim())}`, {
            method: 'PUT',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ payload })
          });
          msg.textContent = 'Saved.';
          await loadTabData();
          renderShell();
        } catch (err) {
          msg.textContent = err.message;
        }
      });
    }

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
          state.user.mustChangePassword = false;
          msg.textContent = 'Password updated securely.';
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
      state.user = me.user;
      saveAuth(state.sessionToken, me.csrfToken);
      await loadTabData();
      renderShell();
    } catch (_) {
      clearAuth();
      renderLogin();
    }
  }
  init();
})();
