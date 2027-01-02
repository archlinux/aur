# Maintainer: coffee <coffee@coffeecat.top>
# Contributor: coffee
#
# Camoufox browser binary (~1.3GB) is mirrored by the camofox-browser project
# in its GitHub releases and bundled in the package, so pacman manages its
# lifecycle. The version is pinned to the npm package's browser-pin.json and
# verified during build; npm handles Node.js deps.

pkgname=camofox-browser-bin
pkgver=1.21.0
pkgrel=1
install='camofox-browser-bin.install'
_camoufox_version=158.0.1-beta.41
_camoufox_mirror=camoufox-backup-428447379
_camoufox_zip="camoufox-${_camoufox_version}-lin.x86_64.zip"
pkgdesc="Anti-detection browser server for AI agents — REST API wrapping Camoufox stealth browser engine (Firefox fork with C++-level fingerprint spoofing)"
arch=('x86_64')
url="https://github.com/jo-inc/camofox-browser"
license=('MIT')
depends=('nodejs>=22')
optdepends=(
  'yt-dlp: YouTube transcript extraction plugin'
)
makedepends=('nodejs>=22')
source=(
  "${pkgname}-${pkgver}.tgz::https://registry.npmjs.org/@askjo/camofox-browser/-/camofox-browser-${pkgver}.tgz"
  "${_camoufox_zip}::https://github.com/jo-inc/camofox-browser/releases/download/${_camoufox_mirror}/${_camoufox_zip}"
)
sha256sums=('SKIP' '3f2eb1d0451fa58e45e43e55f5e6181565069791ae60c0574f0ceb1f01341c33')

prepare() {
  cd "${srcdir}"
  tar xzf "${pkgname}-${pkgver}.tgz"
}

build() {
  cd "${srcdir}/package"

  # Install production deps (skip scripts to avoid impit's only-allow pnpm check)
  npm install --production --no-audit --no-fund --ignore-scripts 2>&1

  # The npm wrapper pins the Camoufox build it was tested against. Fail early
  # if the pinned browser source and browser-pin.json ever drift apart.
  PIN_TAG=$(PIN_FILE="${srcdir}/package/node_modules/camoufox/dist/data-files/browser-pin.json" \
    node -e 'process.stdout.write(String(JSON.parse(require("fs").readFileSync(process.env.PIN_FILE, "utf8")).tag || ""))')
  if [ "${PIN_TAG}" != "v${_camoufox_version}" ]; then
    echo "ERROR: camofox-browser ${pkgver} pins Camoufox ${PIN_TAG}, but _camoufox_version is v${_camoufox_version}" >&2
    exit 1
  fi

  # Rebuild better-sqlite3 native addon (required by camoufox)
  # npm 12 blocks install scripts by default (allow-scripts=[]);
  # we allow it via project-local .npmrc then rebuild only this package.
  echo 'allow-scripts=better-sqlite3' > "${srcdir}/package/.npmrc"
  npm rebuild better-sqlite3 2>&1 || {
    echo "ERROR: Failed to download/compile better-sqlite3 native addon"
    echo "       Check network or install node-gyp build tools."
    exit 1
  }
  rm -f "${srcdir}/package/.npmrc"

  # Apply upstream bugfix: missing `await` on virtualDisplay.get()
  sed -i 's/vdDisplay = localVirtualDisplay.get();/vdDisplay = await localVirtualDisplay.get();/' \
    "${srcdir}/package/server.js"

  # Repack with node_modules for clean install (avoids npm symlinks).
  # The tarball ensures npm treats it as a local file in package(), not
  # a registry package name.
  cd "${srcdir}"
  rm -rf "camofox-browser-${pkgver}"
  mv package "camofox-browser-${pkgver}"
  tar czf "camofox-browser-${pkgver}-bundle.tgz" "camofox-browser-${pkgver}"

}

package() {
  cd "${srcdir}"

  # Install npm package from the repacked tarball (avoids registry lookup)
  npm install -g --prefix "${pkgdir}/usr" \
    "camofox-browser-${pkgver}-bundle.tgz" 2>&1

  # Clean npm artifacts
  find "${pkgdir}/usr" -name ".cache" -type d -exec rm -rf {} + 2>/dev/null || true
  rm -rf "${pkgdir}/usr/etc" 2>/dev/null || true

  # Fix scoped package name
  if [ -d "${pkgdir}/usr/lib/node_modules/@askjo" ]; then
    mkdir -p "${pkgdir}/usr/lib/node_modules"
    ln -sf "@askjo/camofox-browser" \
      "${pkgdir}/usr/lib/node_modules/camofox-browser" 2>/dev/null || true
  fi

  # Extract Camoufox browser binary to package share dir
  CAMOUFOX_ZIP=$(ls "${srcdir}"/camou{fox,cat}-*-lin.x86_64.zip 2>/dev/null | head -1)
  if [ -n "$CAMOUFOX_ZIP" ]; then
    PKG_CACHE="${pkgdir}/usr/share/${pkgname}/camoufox"
    mkdir -p "$PKG_CACHE"
    unzip -qo "$CAMOUFOX_ZIP" -d "$PKG_CACHE"
    # Some fonts in the upstream archive are mode 0600; make the bundled
    # browser readable by normal users before the launcher copies it.
    chmod -R a+rX "$PKG_CACHE"

    # Write version.json from zip filename
    # Filename: camoufox-<VERSION>-<RELEASE>-lin.x86_64.zip or
    #           camoucat-<VERSION>-<RELEASE>-lin.x86_64.zip
    BASENAME=$(basename "$CAMOUFOX_ZIP" .zip)
    # Strip upstream repo prefix and suffix '-lin.x86_64'
    VERREL="${BASENAME#camoufox-}"
    VERREL="${VERREL#camoucat-}"
    VERREL="${VERREL%-lin.x86_64}"
    RELEASE="${VERREL##*-}"
    VERSION="${VERREL%-*}"
    echo "{\"version\":\"$VERSION\",\"release\":\"$RELEASE\"}" \
      > "$PKG_CACHE/version.json"
    # camoufox 0.5.x cleans flat caches that lack this marker.
    touch "$PKG_CACHE/.0.5_FLAG"

    # Remove empty addon dirs (UBO download fails from addons.mozilla.org)
    find "$PKG_CACHE/addons" -type d -empty -delete 2>/dev/null || true

    echo ":: Camoufox binary extracted ($(du -sh "$PKG_CACHE" | cut -f1))"
  else
    echo "Warning: Camoufox zip not found! Binary not bundled."
  fi

  # Launcher wrapper — copy packaged cache on first run (not symlink;
  # Camoufox writes extensions to its cache dir, so it must be user-writable)
  rm -f "${pkgdir}/usr/bin/camofox-browser"
  cat > "${pkgdir}/usr/bin/camofox-browser" << 'WRAPPER'
#!/bin/bash
# Camofox Browser launcher
# First run copies the packaged Camoufox browser cache into ~/.cache/camoufox/
set -euo pipefail

PKG_CACHE="/usr/share/camofox-browser-bin/camoufox"
USER_CACHE="${XDG_CACHE_HOME:-$HOME/.cache}/camoufox"

if [ -f "$PKG_CACHE/version.json" ]; then
    PKG_VER="$(cat "$PKG_CACHE/version.json")"
    USER_VER="$(cat "$USER_CACHE/version.json" 2>/dev/null || true)"
    if [ "$USER_VER" != "$PKG_VER" ] || [ ! -f "$USER_CACHE/.0.5_FLAG" ]; then
        TMP_CACHE="${USER_CACHE}.new.$$"
        rm -rf "$TMP_CACHE"
        mkdir -p "$TMP_CACHE"
        cp -a "$PKG_CACHE/." "$TMP_CACHE/"
        touch "$TMP_CACHE/.0.5_FLAG"
        rm -rf "$USER_CACHE"
        mv "$TMP_CACHE" "$USER_CACHE"
    fi
fi

exec /usr/lib/node_modules/@askjo/camofox-browser/bin/camofox-browser.js "$@"
WRAPPER
  chmod 755 "${pkgdir}/usr/bin/camofox-browser"

  # License (before cleanup)
  install -Dm644 "camofox-browser-${pkgver}/LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE" 2>/dev/null || true

  # Clean leftover from build
  rm -rf "${srcdir}/camofox-browser-${pkgver}"
}
