#!/usr/bin/env python3
"""
Builds TrueRedact (redact.meloza.app) static site + standalone offline Pro ZIP deliverable.
"""
import json
import shutil
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DOCS = ROOT / "docs"
ASSETS = ROOT / "assets"
DELIV_DIR = Path("/Users/zhanghucheng/Documents/盈利/deliverables/dist-first")
CONFIG_PATH = ROOT / "config.json"

DEFAULT_CFG = {
    "domain": "redact.meloza.app",
    "creem_url": "https://www.creem.io/product/REPLACE_ME",
    "price_usd": 19,
    "has_demo_video": False,
}


def load_config():
    if CONFIG_PATH.exists():
        cfg = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
        return {**DEFAULT_CFG, **cfg}
    CONFIG_PATH.write_text(json.dumps(DEFAULT_CFG, indent=2), encoding="utf-8")
    return DEFAULT_CFG


def header_html(is_offline=False):
    nav = (
        '<span class="brand-tag">OFFLINE PRO EDITION · UNLOCKED</span>'
        if is_offline
        else '<nav class="nav-links">'
        '<a href="#tool">Live Redactor</a>'
        '<a href="#why">Why Flattening Matters</a>'
        '<a href="#pricing" class="cta-sm">Get Lifetime Pro ($19)</a>'
        "</nav>"
    )
    return f"""
    <header class="site-hdr">
      <a class="brand" href="./index.html">True<span>Redact</span> <span class="brand-tag">Zero Text Layer · Offline</span></a>
      {nav}
    </header>"""


def footer_html(is_offline=False):
    if is_offline:
        return """
        <footer class="site-ftr">
          <div>TrueRedact Pro Offline Edition · 0 KB uploaded, destructive pixel flattening + zero-text-layer PDF.</div>
          <div>Support: support@meloza.app</div>
        </footer>"""
    return """
    <footer class="site-ftr">
      <div>© 2026 TrueRedact by Meloza · Built for legal, HR &amp; SMB teams tired of Adobe Acrobat Pro's $22.99/mo subscription.</div>
      <div style="display:flex;gap:16px;flex-wrap:wrap;">
        <a href="./terms.html">Terms</a>
        <a href="./privacy.html">Privacy</a>
        <a href="./refund.html">Refunds</a>
        <a href="mailto:support@meloza.app">support@meloza.app</a>
      </div>
    </footer>"""


def build_index_html(cfg, is_offline=False):
    creem_url = cfg["creem_url"]
    price = cfg["price_usd"]
    video_block = ""
    if not is_offline and cfg.get("has_demo_video"):
        video_block = """
        <div class="video-showcase">
          <video autoplay muted loop playsinline controls poster="./assets/demo-poster.jpg">
            <source src="./assets/trueredact-demo-16x9.mp4" type="video/mp4" />
          </video>
        </div>"""

    hero_html = (
        """
        <section class="hero" style="padding:24px 0 16px;">
          <div class="eyebrow">✓ Lifetime Offline Pro Edition Activated · Airplane-Mode Safe</div>
          <h1 style="font-size:2rem;">Irreversible Pixel-Flattening Document Redactor &amp; Zero-Text-Layer PDF</h1>
        </section>"""
        if is_offline
        else f"""
        <section class="hero">
          <div class="eyebrow">Built from r/Acrobat &amp; r/pdf redaction complaints · Zero subscription</div>
          <h1>Permanently Redact Confidential Docs — Without Paying Adobe $23/mo or Uploading Them to the Cloud.</h1>
          <p class="lead">
            Drawing black rectangles in free PDF editors <strong>leaves hidden text copyable underneath</strong>.
            <strong>TrueRedact</strong> destroys sensitive pixels directly in your browser and outputs an
            <strong>irreversible, zero-text-layer, zero-metadata PDF &amp; PNG</strong> — 100% offline with 0 KB uploaded.
          </p>
          <div class="trust-strip">
            <span>✓ Airplane-mode safe (0 bytes leave your machine)</span>
            <span>✓ Destructive pixel burn — impossible to un-redact or Ctrl+C</span>
            <span>✓ Strips hidden text layers &amp; author EXIF metadata</span>
            <span>✓ ${price} once — never pay Adobe's $276/yr subscription</span>
          </div>
          {video_block}
        </section>"""
    )

    marketing_sections = (
        ""
        if is_offline
        else f"""
        <section class="section" id="why">
          <h2>Why "Black Box" Redaction Fails — And Why Adobe Charges $276/Year</h2>
          <p class="sub">Countless law firms, HR teams, and landlords leak SSNs and salaries by drawing black shapes over PDFs instead of flattening pixels.</p>
          <div class="compare-grid">
            <div class="card">
              <h3>⚠️ Free Annotation Tools / Preview</h3>
              <ul>
                <li>Only places a black rectangle layer ON TOP of text</li>
                <li>Anyone can press <strong>Ctrl+A → Copy</strong> to steal the hidden SSN or salary</li>
                <li>Leaves author name, edit history, and hidden metadata intact</li>
              </ul>
            </div>
            <div class="card">
              <h3>💸 Adobe Acrobat Pro ($22.99/mo) &amp; Cloud Sites</h3>
              <ul>
                <li>$276/year recurring fee with notorious early-cancellation penalties</li>
                <li>Cloud "free PDF redactors" force you to upload NDAs &amp; tax docs to unknown servers</li>
                <li>Heavy 2GB installer just to black out 4 lines on a contract</li>
              </ul>
            </div>
            <div class="card" style="border-color:#b91c1c;background:#fff8f8;">
              <h3>🛡️ TrueRedact Local Studio (${price} Once)</h3>
              <ul>
                <li><strong>True pixel destruction</strong> — overwrites raw pixels &amp; rasterizes to zero-text-layer PDF</li>
                <li><strong>100% browser-local</strong> — disconnect Wi-Fi and verify 0 network requests</li>
                <li><strong>Legal exemption stamps</strong> (<code>REDACTED · PII</code>, <code>CONFIDENTIAL</code>, <code>HIPAA</code>, <code>FOIA b(6)</code>)</li>
                <li><strong>Compliance Audit Certificate (.json)</strong> + standalone offline HTML5 file forever</li>
              </ul>
            </div>
          </div>
        </section>

        <section class="section" id="pricing">
          <div class="pricing-box">
            <div class="pricing-top">
              <div>
                <div style="color:#fca5a5;font-weight:800;font-size:0.82rem;text-transform:uppercase;letter-spacing:0.06em;">Founding Privacy Lifetime Pass</div>
                <h2 style="text-align:left;margin:4px 0 0;color:#fff;">TrueRedact Pro + Offline App</h2>
              </div>
              <div class="price-tag">${price} <small>USD once · save $250+/yr vs Adobe</small></div>
            </div>
            <ul>
              <li>✓ Irreversible Zero-Text-Layer Binary PDF (.pdf) export</li>
              <li>✓ Zero EXIF / author / document-history metadata leakage</li>
              <li>✓ Custom legal exemption stamps (PII, HIPAA, FOIA, Confidential)</li>
              <li>✓ Compliance Redaction Audit Certificate (.json)</li>
              <li>✓ Works 100% offline on macOS, Windows &amp; Linux</li>
              <li>✓ Instant download: Standalone Offline HTML5 App (.zip)</li>
            </ul>
            <a class="btn btn-primary" href="{creem_url}" target="_blank" rel="noopener">
              Get TrueRedact Pro Lifetime (${price} One-Time) →
            </a>
            <div class="guarantee">Instant automated download after Creem checkout · 14-day no-questions-asked refund guarantee · support@meloza.app</div>
          </div>
        </section>"""
    )

    css_tag = (
        f"<style>{(ASSETS / 'style.css').read_text(encoding='utf-8')}</style>"
        if is_offline
        else '<link rel="stylesheet" href="./assets/style.css" />'
    )
    js_tag = (
        f"<script>window.__TRUEREDACT_PRO_OFFLINE__ = true;</script>\n<script>{(ASSETS / 'trueredact.js').read_text(encoding='utf-8')}</script>"
        if is_offline
        else '<script src="./assets/trueredact.js"></script>'
    )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>TrueRedact — Irreversible Offline Document Redactor &amp; Flattened PDF ($19 Once)</title>
  <meta name="description" content="Permanently redact confidential contracts, SSNs, and salaries locally in your browser via destructive pixel flattening and zero-text-layer PDF export. Zero cloud uploads, $19 one-time." />
  <link rel="canonical" href="https://{cfg['domain']}/" />
  <meta property="og:title" content="TrueRedact — Irreversible Offline Document Redactor ($19 Once)" />
  <meta property="og:description" content="Stop paying Adobe $23/mo or risking copyable black-box leaks. Permanently flatten &amp; redact sensitive documents 100% offline." />
  <meta property="og:type" content="website" />
  {css_tag}
</head>
<body>
  <div class="wrap">
    {header_html(is_offline)}
    {hero_html}

    <section class="tool-shell" id="tool">
      <div class="tool-topbar">
        <span class="pro-badge" id="tr-pro-badge">Loading...</span>
        <span class="privacy-pill">✈ 0 KB Uploaded · Disconnect Wi-Fi &amp; Test It</span>
      </div>

      <div class="toolbar">
        <div class="toolbar-group">
          <input type="file" id="tr-file-input" accept="image/png,image/jpeg,image/webp" hidden />
          <button type="button" class="btn btn-dark btn-sm" onclick="document.getElementById('tr-file-input').click();">📂 Load Document Image</button>
          <button type="button" class="btn btn-ghost btn-sm" id="tr-btn-sample">✨ Sample NDA</button>
          <button type="button" class="btn btn-primary btn-sm" id="tr-btn-autopii">🔍 Auto-Mask Sample PII Zones</button>
        </div>
        <div class="toolbar-group">
          <select id="tr-stamp-label">
            <option value="REDACTED · PII">Stamp: REDACTED · PII</option>
            <option value="CONFIDENTIAL">Stamp: CONFIDENTIAL</option>
            <option value="HIPAA · PHI">Stamp: HIPAA · PHI</option>
            <option value="FOIA b(6)">Stamp: FOIA b(6)</option>
            <option value="">Solid Black (No Text)</option>
          </select>
          <button type="button" class="btn btn-ghost btn-sm" id="tr-btn-undo">↩ Undo</button>
          <button type="button" class="btn btn-ghost btn-sm" id="tr-btn-clear">✕ Clear</button>
        </div>
      </div>

      <div class="tr-status" id="tr-status">Ready — click &amp; drag across any sensitive line below to draw an irreversible blackout box.</div>

      <div class="stage-wrap">
        <div class="stage-meta">
          <span>DRAG ON DOCUMENT TO BLACKOUT SENSITIVE PIXELS</span>
          <span id="tr-box-count">0 irreversible redaction zones</span>
        </div>
        <canvas id="tr-canvas" width="760" height="980"></canvas>
      </div>

      <div class="export-bar">
        <button type="button" class="btn btn-dark" id="tr-btn-png">⬇ Export Flattened PNG (Free)</button>
        <button type="button" class="btn btn-primary" id="tr-btn-pdf">🛡️ Export Zero-Text-Layer PDF (.pdf) · Pro</button>
        <button type="button" class="btn btn-ghost" id="tr-btn-audit">📋 Export Compliance Audit Log (.json) · Pro</button>
      </div>
    </section>

    {marketing_sections}
    {footer_html(is_offline)}
  </div>
  {js_tag}
</body>
</html>"""


def build_claim_html(cfg):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Download TrueRedact Pro — Instant Access</title>
  <meta name="robots" content="noindex, nofollow" />
  <link rel="stylesheet" href="./assets/style.css" />
</head>
<body>
  <div class="wrap">
    {header_html(False)}
    <div class="prose">
      <h1>Your TrueRedact Pro License &amp; Offline App Are Ready!</h1>
      <p>Thank you! Pro mode is now unlocked in this browser AND your standalone offline TrueRedact Pro ZIP is decrypting locally right now.</p>
      <div id="claim-status" class="tr-status ok">Decrypting your offline Pro package...</div>
      <div id="claim-actions" style="display:none;margin-top:16px;gap:10px;flex-wrap:wrap;">
        <button id="btn-redownload" class="btn btn-primary">Download TrueRedact Pro ZIP Again</button>
        <a class="btn btn-dark" href="./index.html">Open Unlocked Redactor →</a>
      </div>
      <p style="margin-top:20px;font-size:0.88rem;color:#475569;">Need help? Email <a href="mailto:support@meloza.app">support@meloza.app</a> with your Creem order ID.</p>
    </div>
    {footer_html(False)}
  </div>
  <script>
  (async () => {{
    const statusEl = document.getElementById("claim-status");
    const actionsEl = document.getElementById("claim-actions");
    const btnEl = document.getElementById("btn-redownload");
    try {{
      const params = new URLSearchParams(window.location.search);
      const f = params.get("f");
      const k = params.get("k");
      const outName = params.get("n") || "TrueRedact-Pro-Offline-v1.0.zip";
      if (!f || !k) {{
        statusEl.className = "tr-status warn";
        statusEl.textContent = "Missing download token. Please open the redirect URL from your completed Creem checkout.";
        return;
      }}
      window.history.replaceState(null, "", window.location.pathname);
      try {{ localStorage.setItem("trueredact_pro_unlocked", "pro"); }} catch (_) {{}}

      const pad = "=".repeat((4 - (k.length % 4)) % 4);
      const b64 = (k + pad).replace(/-/g, "+").replace(/_/g, "/");
      const rawKey = Uint8Array.from(atob(b64), c => c.charCodeAt(0));

      const resp = await fetch("./downloads/" + encodeURIComponent(f));
      if (!resp.ok) throw new Error("Encrypted package fetch failed (" + resp.status + ")");
      const buf = new Uint8Array(await resp.arrayBuffer());
      const iv = buf.slice(0, 12);
      const data = buf.slice(12);
      const cryptoKey = await crypto.subtle.importKey("raw", rawKey, {{ name: "AES-GCM" }}, false, ["decrypt"]);
      const decrypted = await crypto.subtle.decrypt({{ name: "AES-GCM", iv }}, cryptoKey, data);
      const blobUrl = URL.createObjectURL(new Blob([decrypted], {{ type: "application/zip" }}));

      const trigger = () => {{
        const a = document.createElement("a");
        a.href = blobUrl;
        a.download = outName;
        document.body.appendChild(a);
        a.click();
        a.remove();
      }};
      trigger();
      statusEl.textContent = "✓ Pro unlocked & download started: " + outName;
      actionsEl.style.display = "flex";
      btnEl.onclick = trigger;
    }} catch (err) {{
      statusEl.className = "tr-status warn";
      statusEl.textContent = "Decryption error: " + (err && err.message ? err.message : String(err));
    }}
  }})();
  </script>
</body>
</html>"""


def build_legal_page(cfg, title, body_html):
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1.0">
<title>{title} — TrueRedact</title><link rel="stylesheet" href="./assets/style.css" /></head>
<body><div class="wrap">{header_html(False)}<div class="prose"><h1>{title}</h1>{body_html}</div>{footer_html(False)}</div></body></html>"""


def main():
    cfg = load_config()
    DOCS.mkdir(parents=True, exist_ok=True)
    (DOCS / "assets").mkdir(parents=True, exist_ok=True)
    (DOCS / "downloads").mkdir(parents=True, exist_ok=True)
    DELIV_DIR.mkdir(parents=True, exist_ok=True)

    shutil.copy2(ASSETS / "style.css", DOCS / "assets" / "style.css")
    shutil.copy2(ASSETS / "trueredact.js", DOCS / "assets" / "trueredact.js")

    (DOCS / "index.html").write_text(build_index_html(cfg, is_offline=False), encoding="utf-8")
    (DOCS / "claim.html").write_text(build_claim_html(cfg), encoding="utf-8")
    (DOCS / "terms.html").write_text(
        build_legal_page(cfg, "Terms of Service", "<p>TrueRedact Pro is sold as a one-time lifetime license for personal and business document redaction. Always inspect exported files before legal submission. No subscriptions.</p>"),
        encoding="utf-8",
    )
    (DOCS / "privacy.html").write_text(
        build_legal_page(cfg, "Privacy Policy", "<p>TrueRedact processes every pixel 100% locally inside your web browser. Zero documents or redacted images ever touch any server. Payments are processed by Creem.io.</p>"),
        encoding="utf-8",
    )
    (DOCS / "refund.html").write_text(
        build_legal_page(cfg, "14-Day Refund Policy", "<p>If TrueRedact does not cleanly flatten and redact your documents, email <a href='mailto:support@meloza.app'>support@meloza.app</a> within 14 days for a full 100% refund.</p>"),
        encoding="utf-8",
    )
    (DOCS / "CNAME").write_text(cfg["domain"] + "\n", encoding="utf-8")
    (DOCS / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: https://{cfg['domain']}/sitemap.xml\n", encoding="utf-8")
    (DOCS / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"  <url><loc>https://{cfg['domain']}/</loc></url>\n</urlset>\n",
        encoding="utf-8",
    )

    offline_html = build_index_html(cfg, is_offline=True)
    readme = (
        "TrueRedact Pro — Offline Pixel-Flattening Redactor (v1.0)\n"
        "=========================================================\n\n"
        "1. Double-click `TrueRedact-Pro-Offline.html` to launch in Chrome, Edge, Safari, or Firefox.\n"
        "2. Works 100% offline (even on airplane mode). Zero bytes uploaded.\n"
        "3. Load any contract/ID/paystub scan -> drag blackout boxes -> export irreversible Zero-Text-Layer PDF (.pdf), Flattened PNG, and Compliance Audit Certificate (.json).\n\n"
        "Support: support@meloza.app\n"
    )
    zip_path = DELIV_DIR / "TrueRedact-Pro-Offline-v1.0.zip"
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("TrueRedact-Pro-Offline.html", offline_html)
        zf.writestr("README-START-HERE.txt", readme)

    print(f"Built TrueRedact site at {DOCS} and offline deliverable at {zip_path} ({zip_path.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
