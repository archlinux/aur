# Maintainer: Vitaliy VVS Star <vitaliy <dot> star <at> Gmail-DOT-Com>

pkgname=openmotion-bin
pkgver=0.2.1
pkgrel=1
install=openmotion-bin.install
pkgdesc="Agentic video studio and open-source CapCut alternative (npm installer)"
arch=('any')
url="https://github.com/nexu-io/openmotion"
license=('Apache-2.0')
depends=('nodejs>=22.18.0' 'npm' 'ffmpeg')
makedepends=('nodejs')
optdepends=('chromium: capture and browser automation (or google-chrome/brave)')
provides=('openmotion')
conflicts=('openmotion')
source=("https://registry.npmjs.org/@openmotion/app/-/app-$pkgver.tgz")
sha256sums=('7fb02b674e208796094303c0e9c3c3e46071043c21e1eb118e6535cc920e903f')

# Upstream pins native ffmpeg/Chromium only for mac-arm64 and win-x64.
# Fall back to system tools instead of aborting on Linux.
_patch_runtime() {
  sed -i 's/  assert(found, `No pinned native runtime for ${process.platform}-${process.arch}`);/  if (!found) return null;/' "$1"
}

# The vision runtime (Python + OpenCV) is likewise pinned per platform.
_patch_vision() {
  sed -i 's/  assert(found, `No pinned vision runtime for ${process.platform}-${process.arch}`);/  if (!found) return null;/' "$1/scripts/vision-runtime.mjs"
  sed -i 's/  const config = await visionConfiguration(root);/  const config = await visionConfiguration(root);\n  if (!config) return null;/' "$1/scripts/vision-runtime.mjs"
  sed -i "s/  const config = await ensureVisionRuntime(root);/  const config = await ensureVisionRuntime(root);\n  assert(config, 'Vision tools are unavailable on this platform (no pinned vision runtime for ' + process.platform + '-' + process.arch + ').');/" "$1/skills/openmotion-recreate/scripts/vision-tools.mjs"
}

package() {
  install -d "$pkgdir/usr/lib/openmotion" "$pkgdir/usr/bin"
  cp -a "$srcdir/package/." "$pkgdir/usr/lib/openmotion/"
  chmod -R a+rX "$pkgdir/usr/lib/openmotion"

  _patch_runtime "$pkgdir/usr/lib/openmotion/scripts/npm-runtime.mjs"

  # Patch the bundled application payload and keep its manifest hash consistent.
  local payload="$pkgdir/usr/lib/openmotion/payload/openmotion-application-$pkgver.tar.gz"
  local manifest="$pkgdir/usr/lib/openmotion/payload/release-npm.json"
  local tmp
  tmp=$(mktemp -d)
  bsdtar xf "$payload" -C "$tmp"
  _patch_runtime "$tmp/scripts/npm-runtime.mjs"
  _patch_vision "$tmp"
  (cd "$tmp" && bsdtar --format=gnutar -cf - . | gzip -n >"$payload")
  rm -rf "$tmp"
  local sum
  sum=$(sha256sum "$payload" | cut -d' ' -f1)
  node -e 'const fs=require("fs"),p=process.argv[1];const j=JSON.parse(fs.readFileSync(p));j.application.sha256=process.argv[2];fs.writeFileSync(p,JSON.stringify(j,null,2)+"\n")' "$manifest" "$sum"

  printf '#!/bin/sh\nexec node /usr/lib/openmotion/scripts/npm-installer.mjs "$@"\n' >"$pkgdir/usr/bin/openmotion"
  chmod 755 "$pkgdir/usr/bin/openmotion"
}

