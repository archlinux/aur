'use strict';
/**
 * antigravity-translucent runtime hook (v0.4.4).
 *
 * Loaded at the very top of Antigravity's Electron main process (dist/main.js)
 * before Electron is imported. Enables true compositor-level ARGB window
 * transparency for Hub windows while keeping text, icons, code, and built-in
 * browser tabs fully opaque.
 *
 * Matches Aether's Colours.qml transparency model:
 *   - appearance.transparency.enabled
 *   - appearance.transparency.base (minus 0.1 when scheme.json mode === 'light')
 *   - appearance.transparency.layers (extra alpha for layered surfaces; 0 = clear)
 *
 * Kill switch: ANTIGRAVITY_TRANSLUCENT=0 or `"enabled": false` in
 * ~/.config/antigravity-translucent.json
 */

const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const Module = require('node:module');

if (global.__agyTranslucentLoaded) {
  return;
}
global.__agyTranslucentLoaded = true;

if (process.env.ANTIGRAVITY_TRANSLUCENT === '0') {
  return;
}

const HOME = os.homedir();
const XDG_CONFIG = process.env.XDG_CONFIG_HOME || path.join(HOME, '.config');
const XDG_STATE = process.env.XDG_STATE_HOME || path.join(HOME, '.local', 'state');

const USER_CONFIG_PATH = path.join(XDG_CONFIG, 'antigravity-translucent.json');
const AETHER_SHELL_CONFIG_PATH = path.join(XDG_CONFIG, 'aether', 'shell.json');
const LEGACY_CAELESTIA_SHELL_PATH = path.join(XDG_CONFIG, 'caelestia', 'shell.json');
const AETHER_SCHEME_PATH = path.join(XDG_STATE, 'aether', 'scheme.json');
const LEGACY_CAELESTIA_SCHEME_PATH = path.join(XDG_STATE, 'caelestia', 'scheme.json');
const AETHER_THEME_DIR = path.join(HOME, '.gemini', 'config', 'plugins', 'aether-theme', 'themes');

const DIAG_UID = typeof process.getuid === 'function' ? process.getuid() : 'user';
const DIAG_PATH = path.join(os.tmpdir(), `antigravity-translucent-${DIAG_UID}.json`);

const DEFAULTS = Object.freeze({
  enabled: true,
  followAether: true,
  opacity: 0.82,
  layersOpacity: null,
  sidebarOpacity: null,
  cardOpacity: null,
  mutedOpacity: null,
  codeBgOpacity: null,
  stickyOpacity: null,
  popoverOpacity: null,
  blurPx: 36,
  neutralizeOpaqueContainers: false,
});

function clamp(val, min, max, fallback) {
  const num = Number(val);
  if (!Number.isFinite(num)) return fallback;
  return Math.max(min, Math.min(max, num));
}

function readJsonSafe(filePath) {
  try {
    return JSON.parse(fs.readFileSync(filePath, 'utf8'));
  } catch {
    return null;
  }
}

function hexToRgbNode(hex) {
  const norm = normalizeHex6(hex);
  if (!norm) return null;
  return {
    r: parseInt(norm.slice(1, 3), 16),
    g: parseInt(norm.slice(3, 5), 16),
    b: parseInt(norm.slice(5, 7), 16),
    a: 1,
  };
}

function normalizeHex6(val) {
  if (typeof val !== 'string') return null;
  const s = val.trim().replace(/^#/, '');
  if (/^[0-9a-fA-F]{3}$/.test(s)) {
    return `#${s[0]}${s[0]}${s[1]}${s[1]}${s[2]}${s[2]}`.toLowerCase();
  }
  if (/^[0-9a-fA-F]{6}([0-9a-fA-F]{2})?$/.test(s)) {
    return `#${s.slice(0, 6)}`.toLowerCase();
  }
  return null;
}

function normalizeHexColor(val, allowAlpha) {
  if (typeof val !== 'string') return null;
  const s = val.trim().replace(/^#/, '');
  if (allowAlpha && /^[0-9a-fA-F]{8}$/.test(s)) {
    return `#${s}`.toLowerCase();
  }
  return normalizeHex6(s);
}

function readColour(colours, keys, allowAlpha) {
  for (const key of keys) {
    const val = colours && colours[key];
    if (val === null || val === undefined) continue;
    const norm = normalizeHexColor(String(val), allowAlpha);
    if (norm) return norm;
  }
  return null;
}

function readAetherScheme() {
  const raw =
    readJsonSafe(AETHER_SCHEME_PATH) ||
    readJsonSafe(LEGACY_CAELESTIA_SCHEME_PATH);
  if (!raw || typeof raw !== 'object') {
    return {
      found: false,
      isLight: false,
      fallbackBgHex: null,
      sidebarHex: null,
      cardHex: null,
      colours: {},
    };
  }
  const mode = String(raw.mode || 'dark').toLowerCase();
  const colours = raw.colours && typeof raw.colours === 'object' ? raw.colours : {};
  const fallbackBgHex = normalizeHex6(colours.background) || normalizeHex6(colours.surface) || null;
  return {
    found: true,
    isLight: mode === 'light',
    fallbackBgHex,
    sidebarHex: normalizeHex6(colours.surfaceContainerLow) || null,
    cardHex: normalizeHex6(colours.surfaceContainer) || null,
    colours,
  };
}

function readAetherBootSeeds(isLight, scheme) {
  const s = scheme || readAetherScheme();
  const colours = s.colours && typeof s.colours === 'object' ? s.colours : {};
  const themePath = path.join(AETHER_THEME_DIR, `aether-${isLight ? 'light' : 'dark'}.json`);
  const raw = readJsonSafe(themePath);
  const seeds = raw && raw.seeds && typeof raw.seeds === 'object' ? raw.seeds : {};
  const background =
    normalizeHex6(seeds.background) ||
    s.fallbackBgHex ||
    readColour(colours, ['background', 'surface', 'base'], false);
  const foreground =
    normalizeHex6(seeds.foreground) ||
    readColour(colours, ['onBackground', 'onSurface', 'text'], false);
  const primary = normalizeHex6(seeds.primary) || readColour(colours, ['primary'], false);
  const primaryForeground =
    normalizeHex6(seeds.primaryForeground || seeds.primary_foreground) ||
    readColour(colours, ['onPrimary'], false);
  const codeForeground =
    normalizeHex6(seeds.codeForeground || seeds.code_foreground) ||
    readColour(colours, ['onSurface', 'text'], false) ||
    foreground;
  const sidebar =
    normalizeHex6(seeds.sidebar) ||
    s.sidebarHex ||
    readColour(colours, ['surfaceContainerLow'], false) ||
    background;
  const card =
    normalizeHex6(seeds.card) ||
    s.cardHex ||
    readColour(colours, ['surfaceContainer'], false) ||
    background;
  const muted =
    normalizeHex6(seeds.muted) ||
    readColour(colours, ['surfaceContainerHigh', 'surfaceVariant', 'surfaceContainer'], false) ||
    card;
  return {
    background,
    foreground,
    primary,
    primaryForeground,
    codeForeground,
    sidebar,
    card,
    muted,
    border:
      normalizeHexColor(seeds.border, true) ||
      readColour(colours, ['outlineVariant', 'outline'], true) ||
      null,
    cardBorder:
      normalizeHexColor(seeds.cardBorder, true) ||
      readColour(colours, ['outline', 'outlineVariant'], true) ||
      null,
    link:
      normalizeHex6(seeds.link) ||
      readColour(colours, ['secondary', 'primary'], false) ||
      primary,
  };
}

function resolveEffectiveConfig() {
  const userRaw = readJsonSafe(USER_CONFIG_PATH) || {};
  const userEnabled = userRaw.enabled !== false;
  const followAether = userRaw.followAether !== false;
  const neutralizeOpaqueContainers = userRaw.neutralizeOpaqueContainers === true;

  const scheme = readAetherScheme();
  const bootSeeds = readAetherBootSeeds(scheme.isLight, scheme);
  let baseOpacity = clamp(userRaw.opacity, 0.15, 1.0, DEFAULTS.opacity);
  let layersOpacity =
    userRaw.layersOpacity === null || userRaw.layersOpacity === undefined
      ? 0.0
      : clamp(userRaw.layersOpacity, 0.0, 0.95, 0.0);

  let aetherActive = false;
  let aetherEnabled = null;
  let aetherRawBase = null;
  let aetherRawLayers = null;

  if (followAether) {
    const shell =
      readJsonSafe(AETHER_SHELL_CONFIG_PATH) ||
      readJsonSafe(LEGACY_CAELESTIA_SHELL_PATH);
    const trans = shell && shell.appearance && shell.appearance.transparency;
    if (trans && typeof trans === 'object') {
      aetherActive = true;
      aetherEnabled = trans.enabled !== false;
      aetherRawBase = Number.isFinite(Number(trans.base)) ? Number(trans.base) : null;
      aetherRawLayers = Number.isFinite(Number(trans.layers)) ? Number(trans.layers) : null;

      if (!aetherEnabled) {
        baseOpacity = 1.0;
        layersOpacity = 1.0;
      } else {
        if (aetherRawBase !== null) {
          // Match Aether's Colours.qml: light mode subtracts 0.1 from base transparency.
          const adjusted = aetherRawBase - (scheme.isLight ? 0.1 : 0);
          baseOpacity = clamp(adjusted, 0.15, 0.98, DEFAULTS.opacity);
        }
        if (userRaw.layersOpacity === null || userRaw.layersOpacity === undefined) {
          layersOpacity =
            aetherRawLayers !== null ? clamp(aetherRawLayers, 0.0, 0.95, 0.0) : 0.0;
        }
      }
    }
  }

  const effectiveEnabled = userEnabled && (!followAether || !aetherActive || aetherEnabled !== false);

  const sidebarDefault = clamp(
    layersOpacity > 0 ? Math.min(Math.max(layersOpacity, 0.22), 0.50) : 0.22,
    0.0,
    0.90,
    0.22,
  );
  const sidebarOpacity = !effectiveEnabled
    ? 1.0
    : userRaw.sidebarOpacity === null || userRaw.sidebarOpacity === undefined
      ? sidebarDefault
      : clamp(userRaw.sidebarOpacity, 0.0, 0.90, sidebarDefault);

  const mutedDefault = clamp(Math.max(layersOpacity, 0.30), 0.0, 0.90, 0.30);
  const mutedOpacity = !effectiveEnabled
    ? 1.0
    : userRaw.mutedOpacity === null || userRaw.mutedOpacity === undefined
      ? mutedDefault
      : clamp(userRaw.mutedOpacity, 0.0, 0.90, mutedDefault);

  const cardDefault = clamp(Math.max(layersOpacity, 0.50), 0.0, 0.95, 0.50);
  const cardOpacity = !effectiveEnabled
    ? 1.0
    : userRaw.cardOpacity === null || userRaw.cardOpacity === undefined
      ? cardDefault
      : clamp(userRaw.cardOpacity, 0.0, 0.95, cardDefault);

  const codeBgOpacity = !effectiveEnabled
    ? 1.0
    : userRaw.codeBgOpacity === null || userRaw.codeBgOpacity === undefined
      ? 0.45
      : clamp(userRaw.codeBgOpacity, 0.0, 1.0, 0.45);

  const stickyOpacity = !effectiveEnabled
    ? 1.0
    : userRaw.stickyOpacity === null || userRaw.stickyOpacity === undefined
      ? 0.50
      : clamp(userRaw.stickyOpacity, 0.0, 0.90, 0.50);

  const popoverOpacity = !effectiveEnabled
    ? 1.0
    : userRaw.popoverOpacity === null || userRaw.popoverOpacity === undefined
      ? 0.80
      : clamp(userRaw.popoverOpacity, 0.20, 0.98, 0.80);

  const blurPx = !effectiveEnabled
    ? 0
    : Math.round(clamp(userRaw.blurPx, 0, 80, DEFAULTS.blurPx));
  const stickyBlurPx = !effectiveEnabled ? 0 : Math.round(blurPx * 0.67);

  return {
    enabled: effectiveEnabled,
    userEnabled,
    followAether,
    aetherActive,
    aetherEnabled,
    aetherRawBase,
    aetherRawLayers,
    isLight: scheme.isLight,
    fallbackBgHex: scheme.fallbackBgHex,
    bootSeeds,
    neutralizeOpaqueContainers,
    opacity: Number((effectiveEnabled ? baseOpacity : 1.0).toFixed(4)),
    layersOpacity: Number((effectiveEnabled ? layersOpacity : 1.0).toFixed(4)),
    sidebarOpacity: Number(sidebarOpacity.toFixed(4)),
    cardOpacity: Number(cardOpacity.toFixed(4)),
    mutedOpacity: Number(mutedOpacity.toFixed(4)),
    codeBgOpacity: Number(codeBgOpacity.toFixed(4)),
    stickyOpacity: Number(stickyOpacity.toFixed(4)),
    popoverOpacity: Number(popoverOpacity.toFixed(4)),
    blurPx,
    stickyBlurPx,
  };
}

function buildImmediateBootCss(cfg) {
  if (!cfg || !cfg.enabled) return '';
  const seeds = cfg.bootSeeds && typeof cfg.bootSeeds === 'object' ? cfg.bootSeeds : {};
  const bg =
    hexToRgbNode(seeds.background) ||
    (cfg.isLight ? { r: 247, g: 245, b: 242 } : { r: 19, g: 13, b: 9 });
  const side = hexToRgbNode(seeds.sidebar) || bg;
  const card = hexToRgbNode(seeds.card) || bg;
  const muted = hexToRgbNode(seeds.muted) || card;
  const opacity = Number(Number(cfg.opacity).toFixed(4));
  const sidebarOpacity = Number(Number(cfg.sidebarOpacity).toFixed(4));
  const cardOpacity = Number(Number(cfg.cardOpacity).toFixed(4));
  const mutedOpacity = Number(Number(cfg.mutedOpacity).toFixed(4));
  const codeBgOpacity = Number(Number(cfg.codeBgOpacity).toFixed(4));
  const popoverOpacity = Number(Number(cfg.popoverOpacity).toFixed(4));
  const stickyA = Number(
    clamp(Number(cfg.stickyOpacity), 0.0, 0.90, 0.50).toFixed(4),
  );
  const blurPx = Math.round(clamp(cfg.blurPx, 0, 80, DEFAULTS.blurPx));
  const overlayBlur = blurPx > 0 ? `blur(${blurPx}px) saturate(1.35)` : 'none';
  const overlayA = popoverOpacity;
  const overlaySideA = Number(
    clamp(Math.max(popoverOpacity - 0.04, 0.20), 0.0, 0.98, popoverOpacity).toFixed(4),
  );
  const rgba = (rgb, a) => `rgba(${rgb.r}, ${rgb.g}, ${rgb.b}, ${Number(Number(a).toFixed(4))})`;

  const vars = [
    `  --background: ${rgba(bg, 0)} !important;`,
    `  --content: ${rgba(bg, 0)} !important;`,
    `  --shell: ${rgba(bg, 0)} !important;`,
    `  --shell-canvas: ${rgba(bg, 0)} !important;`,
    `  --sidebar: ${rgba(side, sidebarOpacity)} !important;`,
    `  --color-sidebar: ${rgba(side, sidebarOpacity)} !important;`,
    `  --card: ${rgba(card, cardOpacity)} !important;`,
    `  --muted: ${rgba(muted, mutedOpacity)} !important;`,
    `  --secondary: ${rgba(muted, mutedOpacity)} !important;`,
    `  --editor-code-block-background: ${rgba(card, codeBgOpacity)} !important;`,
    `  --agy-panel-bg: ${rgba(card, overlayA)} !important;`,
    `  --agy-panel-bg-solid: ${rgba(card, overlayA)} !important;`,
    `  --agy-panel-bg-menu: ${rgba(card, overlayA)} !important;`,
    `  --agy-panel-blur: ${overlayBlur} !important;`,
  ];
  if (seeds.foreground) vars.push(`  --foreground: ${seeds.foreground} !important;`);
  if (seeds.primary) vars.push(`  --primary: ${seeds.primary} !important;`);
  if (seeds.primaryForeground) {
    vars.push(`  --primary-foreground: ${seeds.primaryForeground} !important;`);
  }
  if (seeds.border) vars.push(`  --border: ${seeds.border} !important;`);
  if (seeds.cardBorder) vars.push(`  --card-border: ${seeds.cardBorder} !important;`);
  if (seeds.link) vars.push(`  --link: ${seeds.link} !important;`);

  return [
    'html {',
    `  background-color: ${rgba(bg, opacity)} !important;`,
    '  background-image: none !important;',
    '}',
    'body, #root, #app {',
    '  background: transparent !important;',
    '  background-color: transparent !important;',
    '}',
    'iframe, webview {',
    `  color-scheme: ${cfg.isLight ? 'light' : 'dark'} !important;`,
    '  background: transparent !important;',
    '  background-color: transparent !important;',
    '}',
    ':root, html, body, .dark, .light, [data-theme] {',
    ...vars,
    '}',
    '[role="dialog"], [role="alertdialog"], [role="menu"], [role="listbox"], [role="tooltip"],',
    '[aria-modal="true"], [data-radix-popper-content-wrapper] > *,',
    '[data-slot="popover-content"], [data-slot="dialog-content"], [data-slot="dropdown-menu-content"],',
    '[data-slot="select-content"], [data-slot="tooltip-content"], [data-slot="sheet-content"],',
    '[data-slot="command"] {',
    `  --background: ${rgba(card, overlayA)} !important;`,
    `  --shell: ${rgba(card, overlayA)} !important;`,
    `  --shell-canvas: ${rgba(card, overlayA)} !important;`,
    `  --card: ${rgba(card, overlayA)} !important;`,
    `  --popover: ${rgba(card, overlayA)} !important;`,
    `  --sidebar: ${rgba(side, overlaySideA)} !important;`,
    `  background-color: ${rgba(card, overlayA)} !important;`,
    `  backdrop-filter: ${blurPx > 0 ? `blur(${blurPx}px) saturate(1.35)` : 'none'} !important;`,
    '}',
    '[data-radix-portal] {',
    `  --background: ${rgba(card, overlayA)} !important;`,
    `  --content: ${rgba(card, overlayA)} !important;`,
    `  --shell: ${rgba(card, overlayA)} !important;`,
    `  --shell-canvas: ${rgba(card, overlayA)} !important;`,
    `  --card: ${rgba(card, overlayA)} !important;`,
    `  --popover: ${rgba(card, overlayA)} !important;`,
    `  --sidebar: ${rgba(side, overlaySideA)} !important;`,
    `  --color-sidebar: ${rgba(side, overlaySideA)} !important;`,
    `  --muted: ${rgba(card, overlaySideA)} !important;`,
    `  --secondary: ${rgba(card, overlaySideA)} !important;`,
    '}',
    '.sticky, [class*="sticky"] {',
    `  --background: ${rgba(card, stickyA)} !important;`,
    `  --content: ${rgba(card, stickyA)} !important;`,
    `  --shell: ${rgba(card, stickyA)} !important;`,
    `  --shell-canvas: ${rgba(card, stickyA)} !important;`,
    `  --sidebar: ${rgba(side, stickyA)} !important;`,
    `  --color-sidebar: ${rgba(side, stickyA)} !important;`,
    `  --card: ${rgba(card, stickyA)} !important;`,
    '}',
  ].join('\n');
}

function isLocalPluginFrameUrl(url) {
  return (
    typeof url === 'string' &&
    url.length > 0 &&
    /^(plugin:|agy-mcp-app:|https?:\/\/(127\.0\.0\.1|localhost)(:\d+)?(\/|$))/i.test(url)
  );
}

function buildSubframeCss(cfg, baseRgb, cardRgb) {
  if (!cfg || !cfg.enabled || cfg.opacity >= 0.999) return '';
  const effBase =
    baseRgb ||
    hexToRgbNode(cfg.bootSeeds?.background) ||
    hexToRgbNode(cfg.fallbackBgHex) ||
    (cfg.isLight ? { r: 247, g: 245, b: 242 } : { r: 19, g: 19, b: 22 });
  const effCard = cardRgb || hexToRgbNode(cfg.bootSeeds?.card) || effBase;
  const cardA = Number(cfg.cardOpacity.toFixed(4));
  const popoverA = Number(cfg.popoverOpacity.toFixed(4));
  const stickyA = Number(cfg.stickyOpacity.toFixed(4));
  const stickyBlurPx = Math.round(clamp(cfg.stickyBlurPx, 0, 80, 24));
  const blurPx = Math.round(clamp(cfg.blurPx, 0, 80, DEFAULTS.blurPx));
  const overlayBlur = blurPx > 0 ? `blur(${blurPx}px) saturate(1.35)` : 'none';
  return `:root, html {
  color-scheme: ${cfg.isLight ? 'light' : 'dark'} !important;
  --background: rgba(${effBase.r}, ${effBase.g}, ${effBase.b}, ${cardA}) !important;
  --card: rgba(${effCard.r}, ${effCard.g}, ${effCard.b}, ${cardA}) !important;
  --popover: rgba(${effCard.r}, ${effCard.g}, ${effCard.b}, ${popoverA}) !important;
  --agy-panel-bg: rgba(${effCard.r}, ${effCard.g}, ${effCard.b}, ${popoverA}) !important;
  --agy-panel-bg-solid: rgba(${effCard.r}, ${effCard.g}, ${effCard.b}, ${popoverA}) !important;
  --agy-panel-bg-menu: rgba(${effCard.r}, ${effCard.g}, ${effCard.b}, ${popoverA}) !important;
  --agy-panel-blur: ${overlayBlur} !important;
}
html, body {
  background: transparent !important;
  background-color: transparent !important;
}
.sidebar-nav, .sticky, [class*="sticky"] {
  background-color: rgba(${effBase.r}, ${effBase.g}, ${effBase.b}, ${stickyA}) !important;
  backdrop-filter: ${stickyBlurPx > 0 ? `blur(${stickyBlurPx}px) saturate(1.2)` : 'none'} !important;
}`;
}

function syncPluginSubframes(wc, cfg, baseRgb, cardRgb) {
  const frames = (wc && wc.mainFrame && wc.mainFrame.framesInSubtree) || [];
  if (!frames || !frames.length) return;
  const css = buildSubframeCss(cfg, baseRgb, cardRgb);
  const cssJson = JSON.stringify(css);
  const script = `(() => {
  const css = ${cssJson};
  const STYLE_ID = 'agy-translucent-subframe-style';
  const root = document.head || document.documentElement;
  if (!root) return;
  let styleEl = document.getElementById(STYLE_ID);
  if (!css) {
    if (styleEl) styleEl.remove();
    return;
  }
  if (!styleEl) {
    styleEl = document.createElement('style');
    styleEl.id = STYLE_ID;
    root.appendChild(styleEl);
  }
  if (styleEl.textContent !== css) styleEl.textContent = css;
})();`;
  for (const frame of frames) {
    if (!frame || frame === wc.mainFrame) continue;
    if (frame.isDestroyed?.()) continue;
    if (!isLocalPluginFrameUrl(frame.url)) continue;
    if (typeof frame.executeJavaScript !== 'function') continue;
    try {
      Promise.resolve(frame.executeJavaScript(script, true)).catch(() => {});
    } catch {
      // Ignore transient frame/navigation races
    }
  }
}

function buildInspectAndTagScript(cfg) {
  const cfgJson = JSON.stringify(cfg);
  return `(() => {
    const CFG = ${cfgJson};
    const STYLE_ID = 'agy-translucent-style';

    function clearTags() {
      const tagged = document.querySelectorAll ? document.querySelectorAll('[data-agy-trans]') : [];
      for (const el of tagged) {
        el.removeAttribute('data-agy-trans');
      }
    }

    function clearLaunchPanelStyles() {
      const hosts = document.querySelectorAll ? document.querySelectorAll('[data-agy-launch-panel]') : [];
      for (const host of hosts) {
        const sr = host && host.shadowRoot;
        if (!sr || !sr.getElementById) continue;
        const oldLp = sr.getElementById('agy-translucent-lp-style');
        if (oldLp && oldLp.remove) oldLp.remove();
      }
    }

    if (!CFG.enabled || CFG.opacity >= 0.999) {
      const oldStyle = document.getElementById(STYLE_ID);
      if (oldStyle) oldStyle.remove();
      clearLaunchPanelStyles();
      clearTags();
      window.__agyTranslucentActive = false;
      return {
        css: '',
        stats: {
          active: false,
          baseRgb: null,
          cardRgb: null,
          matchedVarCount: 0,
          matchedVarsSample: [],
          appliedVars: [],
          usedBootSeeds: false,
          launchPanelsStyled: 0,
          taggedCounts: { canvas: 0, sidebar: 0, card: 0 },
        },
      };
    }

    const IGNORE_RE = /agy-panel-|findMatch|find-match|diff-|image-gen|-edge$|foreground|[-_]fg$|^--fg|text|ink|border|outline|ring|primary|accent|link|success|warning|error|danger|destructive|info|syntax|prism|token|caret|cursor|selection|shadow|glow|icon|badge|chart|button|switch|checkbox|slider/i;
    const CANVAS_VAR_RE = /^--(color-)?(background|content|shell|shell-canvas|app-background|main-background|chat-background|page-background|canvas)$/i;
    const SIDEBAR_VAR_RE = /^--(color-)?(sidebar|side-bar|sidebar-background|rail|header|titlebar|title-bar|panel|drawer)$/i;
    const MUTED_VAR_RE = /^--(color-)?(muted|secondary|sidebar-secondary|sidebar-muted|subtle|hover)$/i;
    const CARD_VAR_RE = /^--(color-)?(card|card-background|composer|input|elevated)$/i;
    const CODE_BG_VAR_RE = /^--(editor-code-block-background|code-bg|code-background)$/i;
    const POPOVER_VAR_RE = /^--(color-)?(popover|tooltip|menu|dropdown|modal|dialog|overlay|floating|toast)$/i;
    const ROOT_SEL_RE = /(:root|\\bhtml\\b|\\bbody\\b|\\.dark\\b|\\.light\\b|\\[data-theme)/i;
    const VAR_CALL_RE = /var\\(\\s*(--[a-zA-Z0-9_-]+)(?:\\s*,\\s*([^)]+))?\\)/g;

    const RGBA_RE = /rgba?\\(\\s*([\\d.]+)[,\\s]+([\\d.]+)[,\\s]+([\\d.]+)(?:[,\\/\\s]+([\\d.]+%?))?\\s*\\)/i;

    function parseRgbString(str) {
      if (!str || typeof str !== 'string') return null;
      const m = RGBA_RE.exec(str);
      if (!m) return null;
      const r = Math.round(Number(m[1]));
      const g = Math.round(Number(m[2]));
      const b = Math.round(Number(m[3]));
      let a = 1;
      if (m[4] !== undefined) {
        a = m[4].endsWith('%') ? Number(m[4].slice(0, -1)) / 100 : Number(m[4]);
      }
      if (![r, g, b, a].every(Number.isFinite)) return null;
      return { r, g, b, a };
    }

    function hexToRgb(hex) {
      if (!hex || typeof hex !== 'string') return null;
      const s = hex.trim().replace(/^#/, '');
      if (/^[0-9a-fA-F]{6}$/.test(s)) {
        return {
          r: parseInt(s.slice(0, 2), 16),
          g: parseInt(s.slice(2, 4), 16),
          b: parseInt(s.slice(4, 6), 16),
          a: 1,
        };
      }
      if (/^[0-9a-fA-F]{3}$/.test(s)) {
        return {
          r: parseInt(s[0] + s[0], 16),
          g: parseInt(s[1] + s[1], 16),
          b: parseInt(s[2] + s[2], 16),
          a: 1,
        };
      }
      return null;
    }

    function colorDist(c1, c2) {
      const dr = c1.r - c2.r;
      const dg = c1.g - c2.g;
      const db = c1.b - c2.b;
      return Math.sqrt(dr * dr + dg * dg + db * db);
    }

    function luminance(c) {
      const chan = (v) => {
        const n = v / 255;
        return n <= 0.03928 ? n / 12.92 : Math.pow((n + 0.055) / 1.055, 2.4);
      };
      return 0.2126 * chan(c.r) + 0.7152 * chan(c.g) + 0.0722 * chan(c.b);
    }

    function collectRawVars() {
      const raw = Object.create(null);
      const sheets = document.styleSheets || [];
      for (const sheet of sheets) {
        if (sheet.ownerNode && sheet.ownerNode.id === STYLE_ID) continue;
        let rules;
        try {
          rules = sheet.cssRules;
        } catch {
          continue;
        }
        if (!rules) continue;
        for (const rule of rules) {
          const sel = rule.selectorText;
          if (!sel || !ROOT_SEL_RE.test(sel) || !rule.style) continue;
          for (let i = 0; i < rule.style.length; i++) {
            const prop = rule.style[i];
            if (prop && prop.startsWith('--')) {
              const val = rule.style.getPropertyValue(prop);
              if (val && val.trim()) {
                raw[prop] = val.trim();
              }
            }
          }
        }
      }

      // Inline styles on <html> take highest author priority (set by Antigravity themeProvider).
      const rootStyle = document.documentElement && document.documentElement.style;
      if (rootStyle) {
        for (let i = 0; i < rootStyle.length; i++) {
          const prop = rootStyle[i];
          if (prop && prop.startsWith('--')) {
            const val = rootStyle.getPropertyValue(prop);
            if (val && val.trim()) {
              raw[prop] = val.trim();
            }
          }
        }
      }
      return raw;
    }

    function resolveVarValue(val, rawVars, depth) {
      if (!val || depth > 6) return val;
      if (!val.includes('var(')) return val;
      return val.replace(VAR_CALL_RE, (_m, varName, fallback) => {
        const next = rawVars[varName];
        if (next) return resolveVarValue(next, rawVars, depth + 1);
        if (fallback) return resolveVarValue(fallback.trim(), rawVars, depth + 1);
        return '';
      });
    }

    function resolveColor(rawVal, rawVars, probe) {
      const expanded = resolveVarValue(rawVal, rawVars, 0);
      if (!expanded) return null;
      const direct = hexToRgb(expanded) || parseRgbString(expanded);
      if (direct && !probe) return direct;
      if (!probe) return null;
      probe.style.color = '';
      probe.style.color = expanded.trim();
      if (!probe.style.color) return direct;
      const computed = getComputedStyle(probe).color;
      return parseRgbString(computed) || direct;
    }

    function buildCssAndStats() {
      const root = document.documentElement;
      if (!root) {
        return {
          css: '',
          baseRgb: { r: 19, g: 13, b: 9 },
          vars: [],
          sideRgb: null,
          cardRgb: null,
          usedBootSeeds: false,
        };
      }

      const rawVars = collectRawVars();
      let probe = null;
      if (document.createElement) {
        probe = document.createElement('span');
        probe.style.cssText = 'position:fixed;width:0;height:0;opacity:0;pointer-events:none;';
        root.appendChild(probe);
      }

      const inlineBg = root.style
        ? (root.style.getPropertyValue('--background') || '').trim()
        : '';
      const usedBootSeeds = Boolean(!inlineBg || !rawVars['--background']);
      const bootSeeds = CFG.bootSeeds && typeof CFG.bootSeeds === 'object' ? CFG.bootSeeds : {};
      const bootBgRgb = usedBootSeeds ? hexToRgb(bootSeeds.background) : null;
      const bootSideRgb = usedBootSeeds ? hexToRgb(bootSeeds.sidebar) : null;
      const bootCardRgb = usedBootSeeds ? hexToRgb(bootSeeds.card) : null;

      const bgCandidateNames = ['--background', '--app-background', '--color-background', '--bg'];
      let baseRgb = bootBgRgb || null;
      if (!baseRgb) {
        for (const name of bgCandidateNames) {
          if (rawVars[name]) {
            const parsed = resolveColor(rawVars[name], rawVars, probe);
            if (parsed && parsed.a > 0.05) {
              baseRgb = parsed;
              break;
            }
          }
        }
      }
      if (!baseRgb && CFG.fallbackBgHex) {
        baseRgb = hexToRgb(CFG.fallbackBgHex);
      }
      if (!baseRgb) {
        baseRgb = CFG.isLight ? { r: 247, g: 245, b: 242, a: 1 } : { r: 19, g: 19, b: 22, a: 1 };
      }

      let sideRgb = bootSideRgb || null;
      let cardRgb = bootCardRgb || null;
      const mutedRgb = usedBootSeeds ? hexToRgb(bootSeeds.muted) : null;
      let popoverRgb = null;
      const varOverrides = [];
      const matchedNames = [];

      const bootRgbFor = (name) => {
        if (!usedBootSeeds) return null;
        if (CANVAS_VAR_RE.test(name)) return bootBgRgb;
        if (POPOVER_VAR_RE.test(name)) return bootCardRgb || bootBgRgb;
        if (CARD_VAR_RE.test(name)) return bootCardRgb;
        if (SIDEBAR_VAR_RE.test(name)) return bootSideRgb;
        if (MUTED_VAR_RE.test(name)) return mutedRgb || bootCardRgb || bootBgRgb;
        if (CODE_BG_VAR_RE.test(name)) return bootCardRgb || mutedRgb || bootBgRgb;
        return null;
      };

      for (const name of Object.keys(rawVars)) {
        if (IGNORE_RE.test(name)) continue;
        const c = resolveColor(rawVars[name], rawVars, probe);
        if (!c || c.a <= 0.01) continue;
        const seedRgb = bootRgbFor(name);
        if (seedRgb) {
          c.r = seedRgb.r;
          c.g = seedRgb.g;
          c.b = seedRgb.b;
        }

        let alpha = null;
        if (CANVAS_VAR_RE.test(name)) {
          // Fully clear canvas/background tokens so Layer 0 <html> paints the base ONCE.
          alpha = 0;
        } else if (POPOVER_VAR_RE.test(name)) {
          alpha = Math.min(c.a, CFG.popoverOpacity);
          if (!popoverRgb) popoverRgb = c;
        } else if (CARD_VAR_RE.test(name)) {
          alpha = Math.min(c.a, CFG.cardOpacity);
          if (!cardRgb) cardRgb = c;
        } else if (SIDEBAR_VAR_RE.test(name)) {
          alpha = Math.min(c.a, CFG.sidebarOpacity);
          if (!sideRgb) sideRgb = c;
        } else if (MUTED_VAR_RE.test(name)) {
          alpha = Math.min(c.a, CFG.mutedOpacity);
        } else if (CODE_BG_VAR_RE.test(name)) {
          alpha = Math.min(c.a, CFG.codeBgOpacity);
        }

        if (alpha === null) continue;
        const aOut = Number(alpha.toFixed(4));
        varOverrides.push(\`  \${name}: rgba(\${c.r}, \${c.g}, \${c.b}, \${aOut}) !important;\`);
        if (!matchedNames.includes(name)) matchedNames.push(name);
      }

      if (probe && probe.remove) probe.remove();

      if (usedBootSeeds) {
        // Pre-seed root surface tokens from the Aether theme so Default Dark #131313 never flashes.
        const appendVar = (name, value) => {
          varOverrides.push(\`  \${name}: \${value} !important;\`);
          if (!matchedNames.includes(name)) matchedNames.push(name);
        };
        const bgSeed = hexToRgb(bootSeeds.background) || baseRgb;
        const sideSeed = hexToRgb(bootSeeds.sidebar) || sideRgb || bgSeed;
        const cardSeed = hexToRgb(bootSeeds.card) || cardRgb || bgSeed;
        const mutedSeed = mutedRgb || cardSeed;
        const sideA = Number(CFG.sidebarOpacity.toFixed(4));
        const cardA = Number(CFG.cardOpacity.toFixed(4));
        const mutedA = Number(CFG.mutedOpacity.toFixed(4));
        appendVar('--background', \`rgba(\${bgSeed.r}, \${bgSeed.g}, \${bgSeed.b}, 0)\`);
        appendVar('--sidebar', \`rgba(\${sideSeed.r}, \${sideSeed.g}, \${sideSeed.b}, \${sideA})\`);
        appendVar('--color-sidebar', \`rgba(\${sideSeed.r}, \${sideSeed.g}, \${sideSeed.b}, \${sideA})\`);
        appendVar('--card', \`rgba(\${cardSeed.r}, \${cardSeed.g}, \${cardSeed.b}, \${cardA})\`);
        appendVar('--muted', \`rgba(\${mutedSeed.r}, \${mutedSeed.g}, \${mutedSeed.b}, \${mutedA})\`);
        appendVar('--secondary', \`rgba(\${mutedSeed.r}, \${mutedSeed.g}, \${mutedSeed.b}, \${mutedA})\`);
        appendVar('--sidebar-muted', \`rgba(\${mutedSeed.r}, \${mutedSeed.g}, \${mutedSeed.b}, \${mutedA})\`);
        appendVar('--sidebar-secondary', \`rgba(\${mutedSeed.r}, \${mutedSeed.g}, \${mutedSeed.b}, \${mutedA})\`);
        appendVar(
          '--editor-code-block-background',
          \`rgba(\${cardSeed.r}, \${cardSeed.g}, \${cardSeed.b}, \${Number(CFG.codeBgOpacity.toFixed(4))})\`,
        );
        appendVar(
          '--popover',
          \`rgba(\${cardSeed.r}, \${cardSeed.g}, \${cardSeed.b}, \${Number(CFG.popoverOpacity.toFixed(4))})\`,
        );
        if (bootSeeds.foreground) appendVar('--foreground', bootSeeds.foreground);
        if (bootSeeds.primary) appendVar('--primary', bootSeeds.primary);
        if (bootSeeds.primaryForeground) {
          appendVar('--primary-foreground', bootSeeds.primaryForeground);
        }
        if (bootSeeds.border) appendVar('--border', bootSeeds.border);
        if (bootSeeds.cardBorder) appendVar('--card-border', bootSeeds.cardBorder);
        if (bootSeeds.link) appendVar('--link', bootSeeds.link);
      }

      const effSide = sideRgb || baseRgb;
      const effCard = cardRgb || baseRgb;
      const effOverlay = popoverRgb || cardRgb || baseRgb;
      const sideBg = CFG.sidebarOpacity <= 0.001
        ? 'transparent'
        : \`rgba(\${effSide.r}, \${effSide.g}, \${effSide.b}, \${Number(CFG.sidebarOpacity.toFixed(4))})\`;
      const cardBg = CFG.cardOpacity <= 0.001
        ? 'transparent'
        : \`rgba(\${effCard.r}, \${effCard.g}, \${effCard.b}, \${Number(CFG.cardOpacity.toFixed(4))})\`;
      const overlayA = Number(CFG.popoverOpacity.toFixed(4));
      const overlaySideA = Number(
        Math.max(0.0, Math.min(0.98, Math.max(overlayA - 0.04, 0.20))).toFixed(4),
      );
      const rawSticky = Number(CFG.stickyOpacity);
      const stickyA = Number(
        (Number.isFinite(rawSticky) ? Math.max(0.0, Math.min(0.90, rawSticky)) : 0.50).toFixed(4),
      );
      const rawBlur = Number(CFG.blurPx);
      const blurPx = Number.isFinite(rawBlur)
        ? Math.max(0, Math.min(80, Math.round(rawBlur)))
        : 36;
      const blurFilter = blurPx > 0 ? \`blur(\${blurPx}px) saturate(1.35)\` : 'none';

      const cssParts = [
        \`html {\`,
        \`  background-color: rgba(\${baseRgb.r}, \${baseRgb.g}, \${baseRgb.b}, \${Number(CFG.opacity.toFixed(4))}) !important;\`,
        \`  background-image: none !important;\`,
        \`}\`,
        \`body, #root, #app {\`,
        \`  background: transparent !important;\`,
        \`  background-color: transparent !important;\`,
        \`}\`,
        \`iframe, webview {\`,
        \`  color-scheme: \${CFG.isLight ? 'light' : 'dark'} !important;\`,
        \`  background: transparent !important;\`,
        \`  background-color: transparent !important;\`,
        \`}\`,
      ];

      const overlayBlur = blurFilter;
      varOverrides.push(
        \`  --agy-panel-bg: rgba(\${effOverlay.r}, \${effOverlay.g}, \${effOverlay.b}, \${overlayA}) !important;\`,
        \`  --agy-panel-bg-solid: rgba(\${effOverlay.r}, \${effOverlay.g}, \${effOverlay.b}, \${overlayA}) !important;\`,
        \`  --agy-panel-bg-menu: rgba(\${effOverlay.r}, \${effOverlay.g}, \${effOverlay.b}, \${overlayA}) !important;\`,
        \`  --agy-panel-blur: \${overlayBlur} !important;\`,
      );

      if (varOverrides.length > 0) {
        cssParts.push(':root, html, body, .dark, .light, [data-theme] {');
        cssParts.push(...varOverrides);
        cssParts.push('}');
      }

      cssParts.push(
        '[data-agy-trans="canvas"] { background-color: transparent !important; background-image: none !important; }',
        \`[data-agy-trans="sidebar"] { background-color: \${sideBg} !important; background-image: none !important; }\`,
        \`[data-agy-trans="card"] { background-color: \${cardBg} !important; }\`,
        \`[role="dialog"], [role="alertdialog"], [role="menu"], [role="listbox"], [role="tooltip"],\`,
        \`[aria-modal="true"], [data-radix-popper-content-wrapper] > *,\`,
        \`[data-slot="popover-content"], [data-slot="dialog-content"], [data-slot="dropdown-menu-content"],\`,
        \`[data-slot="select-content"], [data-slot="tooltip-content"], [data-slot="sheet-content"],\`,
        \`[data-slot="command"] {\`,
        \`  --background: rgba(\${effOverlay.r}, \${effOverlay.g}, \${effOverlay.b}, \${overlayA}) !important;\`,
        \`  --shell: rgba(\${effOverlay.r}, \${effOverlay.g}, \${effOverlay.b}, \${overlayA}) !important;\`,
        \`  --shell-canvas: rgba(\${effOverlay.r}, \${effOverlay.g}, \${effOverlay.b}, \${overlayA}) !important;\`,
        \`  --card: rgba(\${effCard.r}, \${effCard.g}, \${effCard.b}, \${overlayA}) !important;\`,
        \`  --popover: rgba(\${effOverlay.r}, \${effOverlay.g}, \${effOverlay.b}, \${overlayA}) !important;\`,
        \`  --sidebar: rgba(\${effSide.r}, \${effSide.g}, \${effSide.b}, \${overlaySideA}) !important;\`,
        \`  background-color: rgba(\${effOverlay.r}, \${effOverlay.g}, \${effOverlay.b}, \${overlayA}) !important;\`,
        \`  backdrop-filter: \${blurFilter} !important;\`,
        \`}\`,
        \`[data-radix-portal] {\`,
        \`  --background: rgba(\${effOverlay.r}, \${effOverlay.g}, \${effOverlay.b}, \${overlayA}) !important;\`,
        \`  --content: rgba(\${effOverlay.r}, \${effOverlay.g}, \${effOverlay.b}, \${overlayA}) !important;\`,
        \`  --shell: rgba(\${effOverlay.r}, \${effOverlay.g}, \${effOverlay.b}, \${overlayA}) !important;\`,
        \`  --shell-canvas: rgba(\${effOverlay.r}, \${effOverlay.g}, \${effOverlay.b}, \${overlayA}) !important;\`,
        \`  --card: rgba(\${effCard.r}, \${effCard.g}, \${effCard.b}, \${overlayA}) !important;\`,
        \`  --popover: rgba(\${effOverlay.r}, \${effOverlay.g}, \${effOverlay.b}, \${overlayA}) !important;\`,
        \`  --sidebar: rgba(\${effSide.r}, \${effSide.g}, \${effSide.b}, \${overlaySideA}) !important;\`,
        \`  --color-sidebar: rgba(\${effSide.r}, \${effSide.g}, \${effSide.b}, \${overlaySideA}) !important;\`,
        \`  --muted: rgba(\${effCard.r}, \${effCard.g}, \${effCard.b}, \${overlaySideA}) !important;\`,
        \`  --secondary: rgba(\${effCard.r}, \${effCard.g}, \${effCard.b}, \${overlaySideA}) !important;\`,
        \`}\`,
        \`.sticky, [class*="sticky"] {\`,
        \`  --background: rgba(\${effOverlay.r}, \${effOverlay.g}, \${effOverlay.b}, \${stickyA}) !important;\`,
        \`  --content: rgba(\${effOverlay.r}, \${effOverlay.g}, \${effOverlay.b}, \${stickyA}) !important;\`,
        \`  --shell: rgba(\${effOverlay.r}, \${effOverlay.g}, \${effOverlay.b}, \${stickyA}) !important;\`,
        \`  --shell-canvas: rgba(\${effOverlay.r}, \${effOverlay.g}, \${effOverlay.b}, \${stickyA}) !important;\`,
        \`  --sidebar: rgba(\${effSide.r}, \${effSide.g}, \${effSide.b}, \${stickyA}) !important;\`,
        \`  --color-sidebar: rgba(\${effSide.r}, \${effSide.g}, \${effSide.b}, \${stickyA}) !important;\`,
        \`  --card: rgba(\${effCard.r}, \${effCard.g}, \${effCard.b}, \${stickyA}) !important;\`,
        \`}\`,
      );

      const rawStickyBlur = Number(CFG.stickyBlurPx);
      const stickyBlurPx = Number.isFinite(rawStickyBlur)
        ? Math.max(0, Math.min(80, Math.round(rawStickyBlur)))
        : Math.round(blurPx * 0.67);
      const stickyBlurFilter = stickyBlurPx > 0 ? \`blur(\${stickyBlurPx}px) saturate(1.2)\` : 'none';
      const cardA = Number(CFG.cardOpacity.toFixed(4));
      const rootVars = document.documentElement && document.documentElement.style;
      const readAuthorToken = (name) => {
        if (!usedBootSeeds && rootVars && typeof rootVars.getPropertyValue === 'function') {
          const inline = (rootVars.getPropertyValue(name) || '').trim();
          if (inline) return inline;
        }
        return !usedBootSeeds && rawVars[name] ? rawVars[name] : '';
      };
      const fgColor =
        readAuthorToken('--foreground') ||
        bootSeeds.foreground ||
        (CFG.isLight ? '#1f1a16' : '#f7e2d3');
      const primaryColor =
        readAuthorToken('--primary') ||
        bootSeeds.primary ||
        (CFG.isLight ? '#7d5533' : '#f2bc90');
      const mutedFgColor =
        readAuthorToken('--muted-foreground') ||
        \`color-mix(in srgb, \${fgColor} 68%, transparent)\`;
      const borderColor =
        readAuthorToken('--card-border') ||
        readAuthorToken('--border') ||
        bootSeeds.cardBorder ||
        bootSeeds.border ||
        (CFG.isLight ? 'rgba(20, 24, 32, 0.14)' : 'rgba(255, 255, 255, 0.14)');
      const trackColor = CFG.isLight ? 'rgba(20, 24, 32, 0.10)' : 'rgba(255, 255, 255, 0.10)';
      const lpCss = [
        ':host, .lp, .lp.dark {',
        \`  --lp-bg: rgba(\${effCard.r}, \${effCard.g}, \${effCard.b}, \${cardA}) !important;\`,
        \`  --lp-bare-bg: rgba(\${effCard.r}, \${effCard.g}, \${effCard.b}, \${cardA}) !important;\`,
        \`  --lp-split-bg: rgba(\${effCard.r}, \${effCard.g}, \${effCard.b}, \${cardA}) !important;\`,
        \`  --lp-glass-bg: rgba(\${effCard.r}, \${effCard.g}, \${effCard.b}, \${cardA}) !important;\`,
        \`  --lp-dock-bg: rgba(\${effCard.r}, \${effCard.g}, \${effCard.b}, \${cardA}) !important;\`,
        \`  --lp-info-blur: \${stickyBlurFilter} !important;\`,
        \`  --lp-glass-blur: \${stickyBlurFilter} !important;\`,
        \`  --lp-dock-blur: \${stickyBlurFilter} !important;\`,
        \`  --lp-fg: \${fgColor} !important;\`,
        \`  --lp-acc: \${primaryColor} !important;\`,
        \`  --lp-muted: \${mutedFgColor} !important;\`,
        \`  --lp-line: \${borderColor} !important;\`,
        \`  --lp-glass-border: \${borderColor} !important;\`,
        \`  --lp-dock-border: \${borderColor} !important;\`,
        \`  --lp-track: \${trackColor} !important;\`,
        '}',
        '.lp-tip, .lp-tip.dark {',
        \`  --lp-tip-bg: rgba(\${effOverlay.r}, \${effOverlay.g}, \${effOverlay.b}, \${overlayA}) !important;\`,
        \`  --lp-tip-fg: \${fgColor} !important;\`,
        \`  --lp-tip-border: \${borderColor} !important;\`,
        \`  --lp-tip-blur: \${blurFilter} !important;\`,
        \`  background: rgba(\${effOverlay.r}, \${effOverlay.g}, \${effOverlay.b}, \${overlayA}) !important;\`,
        \`  backdrop-filter: \${blurFilter} !important;\`,
        \`  -webkit-backdrop-filter: \${blurFilter} !important;\`,
        '}',
      ].join('\\n');

      return {
        css: cssParts.join('\\n'),
        baseRgb,
        cardRgb: effCard,
        vars: matchedNames,
        usedBootSeeds,
        lpCtx: { css: lpCss },
      };
    }

    const SKIP_TAGS = new Set(['SVG', 'CANVAS', 'IMG', 'VIDEO', 'IFRAME', 'WEBVIEW', 'PRE', 'CODE', 'BUTTON', 'INPUT', 'TEXTAREA', 'SELECT']);
    const SKIP_SELECTOR = 'svg, canvas, img, video, iframe, webview, pre, code, button, input, textarea, select, [role="dialog"], [role="alertdialog"], [role="menu"], [role="listbox"], [role="tooltip"], [data-radix-popper-content-wrapper], [data-radix-portal], [aria-modal="true"]';
    const CONTAINER_SELECTOR = 'div, main, aside, nav, header, footer, section, article';

    function isInsideSkipped(el) {
      if (!el) return true;
      if (SKIP_TAGS.has(el.tagName)) return true;
      if (typeof el.closest === 'function') {
        try {
          if (el.closest(SKIP_SELECTOR)) return true;
        } catch {
          // Ignore unsupported selector in minimal mock DOMs
        }
      }
      return false;
    }

    function sweepDom(baseRgb) {
      const counts = { canvas: 0, sidebar: 0, card: 0 };
      if (!CFG.neutralizeOpaqueContainers || !document.body || !document.body.querySelectorAll) {
        return counts;
      }
      const isDark = luminance(baseRgb) < 0.45;
      const nodes = document.body.querySelectorAll(CONTAINER_SELECTOR);
      const vw = window.innerWidth || 1280;
      const vh = window.innerHeight || 800;

      for (const el of nodes) {
        if (el.id === 'root' || el.id === 'app') continue;
        if (isInsideSkipped(el)) continue;

        const existing = el.getAttribute && el.getAttribute('data-agy-trans');
        if (existing) {
          if (counts[existing] !== undefined) counts[existing] += 1;
          continue;
        }

        if (typeof el.getBoundingClientRect !== 'function') continue;
        const rect = el.getBoundingClientRect();
        if (!rect || rect.width < 120 || rect.height < 48) continue;

        const style = getComputedStyle(el);
        const bg = parseRgbString(style && style.backgroundColor);
        if (!bg || bg.a < 0.9) continue;

        const dist = colorDist(bg, baseRgb);
        const sat = Math.max(bg.r, bg.g, bg.b) - Math.min(bg.r, bg.g, bg.b);
        const lum = luminance(bg);
        const samePolarityNeutral =
          sat <= 32 && ((isDark && lum < 0.14) || (!isDark && lum > 0.72));

        if (dist > 48 && !samePolarityNeutral) continue;

        const tag = el.tagName;
        const isSidebarLike =
          tag === 'ASIDE' ||
          tag === 'NAV' ||
          tag === 'HEADER' ||
          (rect.left <= 8 && rect.width <= 400 && rect.height >= vh * 0.45);

        let bucket;
        if (isSidebarLike) {
          bucket = 'sidebar';
        } else if ((rect.width >= vw * 0.35 && rect.height >= vh * 0.3) || dist <= 10) {
          bucket = 'canvas';
        } else {
          bucket = 'card';
        }

        el.setAttribute('data-agy-trans', bucket);
        counts[bucket] += 1;
      }
      return counts;
    }

    function applyInDomMirror(css) {
      const head = document.head || document.documentElement;
      if (!head || !document.createElement) return;
      let styleEl = document.getElementById(STYLE_ID);
      if (!styleEl) {
        styleEl = document.createElement('style');
        styleEl.id = STYLE_ID;
        head.appendChild(styleEl);
      }
      if (styleEl.textContent !== css) {
        styleEl.textContent = css;
      }
      if (head.lastElementChild !== styleEl && head.appendChild) {
        head.appendChild(styleEl);
      }
    }

    function syncLaunchPanels(lpCtx) {
      if (!document.querySelectorAll) return 0;
      const hosts = document.querySelectorAll('[data-agy-launch-panel]');
      if (!hosts || !hosts.length) return 0;
      const LP_STYLE_ID = 'agy-translucent-lp-style';
      const css = lpCtx && typeof lpCtx.css === 'string' ? lpCtx.css : '';
      let styled = 0;
      for (const host of hosts) {
        const sr = host && host.shadowRoot;
        if (!sr) continue;
        let styleEl = sr.getElementById ? sr.getElementById(LP_STYLE_ID) : null;
        if (!css) {
          if (styleEl && styleEl.remove) styleEl.remove();
          continue;
        }
        if (!styleEl && document.createElement && sr.appendChild) {
          styleEl = document.createElement('style');
          styleEl.id = LP_STYLE_ID;
          sr.appendChild(styleEl);
        }
        if (styleEl) {
          if (styleEl.textContent !== css) {
            styleEl.textContent = css;
          }
          if (sr.lastElementChild !== styleEl && sr.appendChild) {
            sr.appendChild(styleEl);
          }
          styled += 1;
        }
      }
      return styled;
    }

    function runPass() {
      const built = buildCssAndStats();
      applyInDomMirror(built.css);
      const taggedCounts = sweepDom(built.baseRgb);
      const launchPanelsStyled = syncLaunchPanels(built.lpCtx);
      window.__agyTranslucentActive = true;
      window.__agyTranslucentLastBase = built.baseRgb;
      window.__agyTranslucentLastLpCtx = built.lpCtx;
      return {
        css: built.css,
        stats: {
          active: true,
          baseRgb: built.baseRgb,
          cardRgb: built.cardRgb || null,
          matchedVarCount: built.vars.length,
          matchedVarsSample: built.vars.slice(0, 20),
          appliedVars: built.vars,
          usedBootSeeds: Boolean(built.usedBootSeeds),
          launchPanelsStyled,
          taggedCounts,
        },
      };
    }

    window.__agyTranslucentCfg = CFG;
    window.__agyTranslucentRun = runPass;
    const result = runPass();

    if (!window.__agyTranslucentObserved && typeof MutationObserver === 'function') {
      window.__agyTranslucentObserved = true;
      let rootTimer = null;
      let bodyTimer = null;
      let themeSignalTimer = null;

      const scheduleRoot = () => {
        if (!themeSignalTimer) {
          themeSignalTimer = setTimeout(() => {
            themeSignalTimer = null;
            try {
              console.debug('__AGY_TRANSLUCENT_THEME_CHANGED__');
            } catch {
              // Ignore if console is unavailable
            }
          }, 50);
        }
        if (rootTimer) return;
        rootTimer = setTimeout(() => {
          rootTimer = null;
          if (typeof window.__agyTranslucentRun === 'function') {
            window.__agyTranslucentRun();
          }
        }, 80);
      };

      const scheduleSweep = () => {
        if (bodyTimer) return;
        bodyTimer = setTimeout(() => {
          bodyTimer = null;
          if (window.__agyTranslucentLastBase) {
            sweepDom(window.__agyTranslucentLastBase);
          }
          if (window.__agyTranslucentLastLpCtx) {
            syncLaunchPanels(window.__agyTranslucentLastLpCtx);
          }
        }, 60);
      };

      if (document.documentElement) {
        new MutationObserver(scheduleRoot).observe(document.documentElement, {
          attributes: true,
          attributeFilter: ['style', 'class', 'data-theme'],
        });
      }
      if (document.body) {
        new MutationObserver(scheduleSweep).observe(document.body, {
          childList: true,
          subtree: true,
        });
      }
    }

    return result;
  })();`;
}

const wcStates = new Map();
const webviewGuests = new Map();
let webContentsCreatedHooked = false;

function refreshWebviewGuest(guestWc) {
  const state = webviewGuests.get(guestWc);
  if (!state || !guestWc || guestWc.isDestroyed?.()) return;
  if (!isLocalPluginFrameUrl(guestWc.getURL?.())) return;
  const cfg = resolveEffectiveConfig();
  const css = buildSubframeCss(cfg, null, null);
  if (css === state.lastCss) return;
  if (!css) {
    const prevKey = state.cssKey;
    state.cssKey = null;
    state.lastCss = '';
    if (prevKey && typeof guestWc.removeInsertedCSS === 'function') {
      Promise.resolve(guestWc.removeInsertedCSS(prevKey)).catch(() => {});
    }
    return;
  }
  if (typeof guestWc.insertCSS !== 'function') return;
  const prevKey = state.cssKey;
  Promise.resolve(guestWc.insertCSS(css, { cssOrigin: 'user' }))
    .then((nextKey) => {
      if (!nextKey) return;
      if (webviewGuests.get(guestWc) !== state) return;
      state.cssKey = nextKey;
      state.lastCss = css;
      if (prevKey && prevKey !== nextKey && typeof guestWc.removeInsertedCSS === 'function') {
        Promise.resolve(guestWc.removeInsertedCSS(prevKey)).catch(() => {});
      }
    })
    .catch(() => {});
}

function writeDiagnostics(cfg, stats) {
  try {
    const payload = {
      pid: process.pid,
      updatedAt: new Date().toISOString(),
      effectiveConfig: cfg,
      ...(stats || {}),
    };
    const tmp = `${DIAG_PATH}.tmp`;
    fs.writeFileSync(tmp, JSON.stringify(payload, null, 2) + '\n', { mode: 0o600 });
    fs.renameSync(tmp, DIAG_PATH);
  } catch {
    // Non-fatal diagnostic write failure
  }
}

async function refreshWebContents(wc) {
  if (!wc || wc.isDestroyed?.()) {
    wcStates.delete(wc);
    return;
  }
  const state = wcStates.get(wc);
  if (!state) return;
  if (state.refreshing) {
    state.pending = true;
    return;
  }

  state.refreshing = true;
  try {
    const cfg = resolveEffectiveConfig();
    const res = await wc.executeJavaScript(buildInspectAndTagScript(cfg), true);
    if (wc.isDestroyed?.()) return;

    const css = res && typeof res.css === 'string' ? res.css : '';
    const stats = res && res.stats ? res.stats : null;
    const baseRgb = stats && stats.baseRgb ? stats.baseRgb : null;
    const cardRgb = stats && stats.cardRgb ? stats.cardRgb : null;
    state.lastSubframeCtx = { cfg, baseRgb, cardRgb };
    syncPluginSubframes(wc, cfg, baseRgb, cardRgb);

    if (typeof wc.insertCSS === 'function') {
      const prevKey = state.cssKey;
      if (css && css !== state.lastCss) {
        const nextKey = await wc.insertCSS(css, { cssOrigin: 'user' }).catch(() => null);
        if (nextKey) {
          const staleKeys = new Set();
          if (prevKey && prevKey !== nextKey) staleKeys.add(prevKey);
          if (state.cssKey && state.cssKey !== nextKey) staleKeys.add(state.cssKey);
          state.cssKey = nextKey;
          state.lastCss = css;
          if (typeof wc.removeInsertedCSS === 'function') {
            for (const staleKey of staleKeys) {
              await wc.removeInsertedCSS(staleKey).catch(() => {});
            }
          }
        }
      } else if (!css && (prevKey || state.cssKey || state.lastCss)) {
        const staleKey = state.cssKey || prevKey;
        if (staleKey && typeof wc.removeInsertedCSS === 'function') {
          await wc.removeInsertedCSS(staleKey).catch(() => {});
        }
        state.cssKey = null;
        state.lastCss = '';
      }
    }

    writeDiagnostics(cfg, stats);
  } catch {
    // Ignore transient navigation/destruction races
  } finally {
    state.refreshing = false;
    if (state.pending) {
      state.pending = false;
      void refreshWebContents(wc);
    }
  }
}

function refreshAllTracked() {
  for (const wc of Array.from(wcStates.keys())) {
    void refreshWebContents(wc);
  }
  for (const guestWc of Array.from(webviewGuests.keys())) {
    refreshWebviewGuest(guestWc);
  }
}

function attachHubInjector(wc) {
  if (!wc || wcStates.has(wc)) return;
  wcStates.set(wc, {
    cssKey: null,
    lastCss: '',
    refreshing: false,
    pending: false,
    lastSubframeCtx: null,
  });

  const run = () => {
    void refreshWebContents(wc);
  };

  const injectBootCss = () => {
    const state = wcStates.get(wc);
    if (!state || state.cssKey !== null || typeof wc.insertCSS !== 'function') return;
    try {
      const cfg = resolveEffectiveConfig();
      if (!cfg.enabled || !cfg.followAether || !cfg.bootSeeds || !cfg.bootSeeds.background) {
        return;
      }
      const bootCss = buildImmediateBootCss(cfg);
      if (!bootCss) return;
      const bootKeyPromise = wc.insertCSS(bootCss, { cssOrigin: 'user' });
      Promise.resolve(bootKeyPromise)
        .then((key) => {
          if (!key) return;
          const current = wcStates.get(wc);
          const stale =
            current !== state ||
            Boolean(wc.isDestroyed && wc.isDestroyed()) ||
            (state.cssKey !== null && state.cssKey !== key);
          if (stale) {
            if (typeof wc.removeInsertedCSS === 'function') {
              Promise.resolve(wc.removeInsertedCSS(key)).catch(() => {});
            }
            return;
          }
          state.cssKey = key;
          state.lastCss = bootCss;
        })
        .catch(() => {});
    } catch {
      // Ignore boot pre-seed failures; refreshWebContents will retry.
    }
  };

  const followupTimers = new Set();
  const clearFollowups = () => {
    for (const t of followupTimers) clearTimeout(t);
    followupTimers.clear();
  };
  const scheduleFollowups = () => {
    clearFollowups();
    for (const delay of [600, 1800]) {
      const t = setTimeout(() => {
        followupTimers.delete(t);
        void refreshWebContents(wc);
      }, delay);
      followupTimers.add(t);
    }
  };

  let themeTimer = null;
  const scheduleThemeRefresh = () => {
    if (themeTimer) clearTimeout(themeTimer);
    themeTimer = setTimeout(() => {
      themeTimer = null;
      void refreshWebContents(wc);
    }, 30);
  };

  let subframeTimer = null;
  const scheduleSubframeSync = () => {
    if (subframeTimer) clearTimeout(subframeTimer);
    subframeTimer = setTimeout(() => {
      subframeTimer = null;
      if (wc.isDestroyed?.()) return;
      const state = wcStates.get(wc);
      const ctx = state && state.lastSubframeCtx;
      if (ctx) {
        syncPluginSubframes(wc, ctx.cfg, ctx.baseRgb, ctx.cardRgb);
      } else {
        syncPluginSubframes(wc, resolveEffectiveConfig(), null, null);
      }
    }, 40);
  };

  wc.on?.('dom-ready', () => {
    injectBootCss();
    run();
    scheduleFollowups();
  });
  wc.on?.('did-finish-load', run);
  wc.on?.('did-navigate-in-page', run);
  wc.on?.('did-frame-finish-load', scheduleSubframeSync);
  wc.on?.('did-frame-navigate', scheduleSubframeSync);
  wc.on?.('console-message', (...args) => {
    let message;
    if (args[0] && typeof args[0] === 'object' && 'message' in args[0]) {
      message = args[0].message;
    } else {
      // Legacy Electron signature: (event, level, message, line, sourceId)
      message = args[2];
    }
    if (message === '__AGY_TRANSLUCENT_THEME_CHANGED__') {
      scheduleThemeRefresh();
    }
  });
  wc.once?.('destroyed', () => {
    clearFollowups();
    if (themeTimer) clearTimeout(themeTimer);
    themeTimer = null;
    if (subframeTimer) clearTimeout(subframeTimer);
    subframeTimer = null;
    wcStates.delete(wc);
  });
}

let focusTimer = null;
function attachHubFocusRefresh(win) {
  if (!win || typeof win.on !== 'function') return;
  win.on('focus', () => {
    if (focusTimer) clearTimeout(focusTimer);
    focusTimer = setTimeout(() => {
      focusTimer = null;
      refreshAllTracked();
    }, 100);
  });
}

function isHubWindowOptions(opts) {
  if (!opts || typeof opts !== 'object') return false;
  if (opts.webPreferences && opts.webPreferences.offscreen) return false;
  return opts.titleBarStyle === 'hidden' || opts.frame === false;
}

function isHubWcvOptions(opts) {
  const wp = opts && opts.webPreferences;
  if (!wp || typeof wp.preload !== 'string') return false;
  return path.basename(wp.preload) === 'preload.js';
}

function isCurtainViewOptions(opts) {
  const wp = opts && opts.webPreferences;
  return Boolean(wp && wp.javascript === false && wp.sandbox === true);
}

function isLoadingOverlayViewOptions(opts) {
  const wp = opts && opts.webPreferences;
  return Boolean(
    wp &&
      wp.nodeIntegration === false &&
      wp.contextIsolation === true &&
      !wp.preload &&
      !wp.sandbox &&
      !wp.partition,
  );
}

function forceTransparentSetter(obj) {
  if (!obj || typeof obj.setBackgroundColor !== 'function') return;
  const orig = obj.setBackgroundColor.bind(obj);
  obj.__agyOrigSetBackgroundColor = orig;
  try {
    orig('#00000000');
  } catch {
    // Ignore if platform rejects before ready
  }
  obj.setBackgroundColor = function patchedSetBackgroundColor(_color) {
    return orig('#00000000');
  };
}

function patchCurtainWebContents(wc) {
  if (!wc) return;
  if (typeof wc.insertCSS === 'function') {
    const origInsertCSS = wc.insertCSS.bind(wc);
    wc.insertCSS = function patchedInsertCSS(_css, options) {
      return origInsertCSS('html, body { background: transparent !important; }', options);
    };
  }
  if (typeof wc.loadURL === 'function') {
    const origLoadURL = wc.loadURL.bind(wc);
    wc.loadURL = function patchedLoadURL(url, options) {
      if (typeof url === 'string' && url.startsWith('data:text/html')) {
        return origLoadURL(
          'data:text/html;charset=utf-8,<!doctype html><html><body style="margin:0;background:transparent"></body></html>',
          options
        );
      }
      return origLoadURL(url, options);
    };
  }
}

function patchLoadingOverlayWebContents(wc) {
  if (!wc || typeof wc.loadURL !== 'function') return;
  const origLoadURL = wc.loadURL.bind(wc);
  wc.loadURL = function patchedLoadURL(url, options) {
    if (typeof url === 'string' && url.startsWith('data:text/html')) {
      try {
        const comma = url.indexOf(',');
        if (comma !== -1) {
          const meta = url.slice(0, comma);
          const encoded = url.slice(comma + 1);
          const html = /;base64/i.test(meta)
            ? Buffer.from(encoded, 'base64').toString('utf8')
            : decodeURIComponent(encoded);
          if (html.includes('logo-pulse')) {
            const cfg = resolveEffectiveConfig();
            const seedHex =
              (cfg.bootSeeds && cfg.bootSeeds.background) || cfg.fallbackBgHex;
            const rgb =
              hexToRgbNode(seedHex) ||
              (cfg.isLight
                ? { r: 247, g: 245, b: 242 }
                : { r: 19, g: 19, b: 19 });
            const rgba = `rgba(${rgb.r}, ${rgb.g}, ${rgb.b}, ${cfg.opacity})`;
            const textColor =
              (cfg.bootSeeds && (cfg.bootSeeds.primary || cfg.bootSeeds.foreground)) ||
              (cfg.isLight ? '#7f5632' : '#f2bc90');
            let patched = html.replace(
              /background:\s*#[0-9a-fA-F]{3,8}\b/gi,
              `background: ${rgba}`,
            );
            patched = patched.replace(
              /background-color:\s*#[0-9a-fA-F]{3,8}\b/gi,
              `background-color: ${rgba}`,
            );
            patched = patched.replace(
              /(^|["'{;\s])color:\s*#[0-9a-fA-F]{3,8}\b/gi,
              `$1color: ${textColor}`,
            );
            const nextEncoded = /;base64/i.test(meta)
              ? Buffer.from(patched, 'utf8').toString('base64')
              : encodeURIComponent(patched);
            url = `${meta},${nextEncoded}`;
          }
        }
      } catch {
        // Fall through with original URL on malformed data URL
      }
    }
    return origLoadURL(url, options);
  };
}

function wrapElectronClass(OrigClass, onConstruct) {
  if (typeof OrigClass !== 'function') return OrigClass;
  return new Proxy(OrigClass, {
    construct(target, args, newTarget) {
      const opts = args[0] && typeof args[0] === 'object' ? args[0] : null;
      return onConstruct(target, opts, args, newTarget);
    },
  });
}

let watchersStarted = false;
function startConfigWatchers() {
  if (watchersStarted) return;
  watchersStarted = true;

  let debounceTimer = null;
  const scheduleRefresh = () => {
    if (debounceTimer) clearTimeout(debounceTimer);
    debounceTimer = setTimeout(() => {
      debounceTimer = null;
      refreshAllTracked();
    }, 150);
  };

  const watchTargets = [
    [path.dirname(USER_CONFIG_PATH), /^antigravity-translucent\.json$/],
    [path.dirname(AETHER_SHELL_CONFIG_PATH), /^shell\.json$/],
    [path.dirname(AETHER_SCHEME_PATH), /^scheme\.json$/],
    [AETHER_THEME_DIR, /^aether-(dark|light)\.json$/],
  ];

  for (const [dir, matcher] of watchTargets) {
    try {
      if (!fs.existsSync(dir)) continue;
      const watcher = fs.watch(dir, { persistent: false }, (_eventType, changed) => {
        if (!changed || matcher.test(String(changed))) {
          scheduleRefresh();
        }
      });
      watcher.on?.('error', () => {});
    } catch {
      // Non-fatal: config still applies on load/reload/focus
    }
  }
}

function patchElectronExports(electron) {
  if (!electron || typeof electron !== 'object' || electron.__agyTranslucentPatched) {
    return electron;
  }

  try {
    electron.app?.commandLine?.appendSwitch?.('enable-transparent-visuals');
  } catch {
    // Ignore if unavailable (e.g., mocked test environment)
  }

  startConfigWatchers();

  if (!webContentsCreatedHooked) {
    webContentsCreatedHooked = true;
    electron.app?.on?.('web-contents-created', (_event, guestWc) => {
      if (!guestWc || guestWc.getType?.() !== 'webview') return;
      const state = { cssKey: null, lastCss: '' };
      const onGuestReady = () => {
        if (!isLocalPluginFrameUrl(guestWc.getURL?.())) return;
        if (!webviewGuests.has(guestWc)) {
          webviewGuests.set(guestWc, state);
          guestWc.once?.('destroyed', () => {
            webviewGuests.delete(guestWc);
          });
        }
        refreshWebviewGuest(guestWc);
      };
      guestWc.on?.('dom-ready', onGuestReady);
      guestWc.on?.('did-finish-load', onGuestReady);
    });
  }

  const patchTarget = {};
  if (typeof electron.BaseWindow === 'function') {
    patchTarget.BaseWindow = wrapElectronClass(electron.BaseWindow, (Target, opts, args, newTarget) => {
      const hub = isHubWindowOptions(opts);
      if (hub) {
        opts.transparent = true;
        opts.frame = false;
        opts.backgroundColor = '#00000000';
      }
      const instance = Reflect.construct(Target, args, newTarget);
      if (hub) {
        forceTransparentSetter(instance);
        attachHubFocusRefresh(instance);
      }
      return instance;
    });
  }

  if (typeof electron.BrowserWindow === 'function') {
    patchTarget.BrowserWindow = wrapElectronClass(electron.BrowserWindow, (Target, opts, args, newTarget) => {
      const hub = isHubWindowOptions(opts);
      if (hub) {
        opts.transparent = true;
        opts.frame = false;
        opts.backgroundColor = '#00000000';
      }
      const instance = Reflect.construct(Target, args, newTarget);
      if (hub) {
        forceTransparentSetter(instance);
        attachHubFocusRefresh(instance);
        if (instance.webContents) {
          attachHubInjector(instance.webContents);
        }
      }
      return instance;
    });
  }

  if (typeof electron.WebContentsView === 'function') {
    patchTarget.WebContentsView = wrapElectronClass(electron.WebContentsView, (Target, opts, args, newTarget) => {
      const hubWcv = isHubWcvOptions(opts);
      const curtain = !hubWcv && isCurtainViewOptions(opts);
      const loadingOverlay = !hubWcv && !curtain && isLoadingOverlayViewOptions(opts);
      if (hubWcv || curtain || loadingOverlay) {
        opts.webPreferences = { ...opts.webPreferences, transparent: true };
      }
      const instance = Reflect.construct(Target, args, newTarget);
      if (hubWcv) {
        forceTransparentSetter(instance);
        if (instance.webContents) {
          attachHubInjector(instance.webContents);
        }
      } else if (curtain) {
        forceTransparentSetter(instance);
        patchCurtainWebContents(instance.webContents);
      } else if (loadingOverlay) {
        forceTransparentSetter(instance);
        patchLoadingOverlayWebContents(instance.webContents);
      }
      return instance;
    });
  }

  if (typeof electron.View === 'function') {
    patchTarget.View = wrapElectronClass(electron.View, (Target, _opts, args, newTarget) => {
      const instance = Reflect.construct(Target, args, newTarget);
      forceTransparentSetter(instance);
      return instance;
    });
  }

  return new Proxy(electron, {
    get(target, prop, receiver) {
      if (prop === '__agyTranslucentPatched') return true;
      if (Object.prototype.hasOwnProperty.call(patchTarget, prop)) {
        return patchTarget[prop];
      }
      return Reflect.get(target, prop, receiver);
    },
  });
}

const origLoad = Module._load;
Module._load = function patchedModuleLoad(request, parent, isMain) {
  const loaded = origLoad.call(this, request, parent, isMain);
  if (request === 'electron') {
    return patchElectronExports(loaded);
  }
  return loaded;
};

global.__agyTranslucent = {
  resolveEffectiveConfig,
  buildImmediateBootCss,
  buildInspectAndTagScript,
  isLocalPluginFrameUrl,
  buildSubframeCss,
  syncPluginSubframes,
  refreshWebContents,
  patchElectronExports,
  DIAG_PATH,
};
