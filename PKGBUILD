# Submitter: s1mpleog
# Maintainer: notyusufkhalifa
#
# Build Details:
# Chromium 159.0.8134.0 (Official Build) unstable (Linux 64-bit)
# Features: No Sync | WebRTC Enabled | Widevine Enabled
# Revision: 603645e77f1b441cfc1b3c097807691cc33d6681-refs/heads/main@{#1731901}
# Compiler: clang (+lld_linker +thinlto +pgo +avx2 +fma +polly +compiler_optimizations +linker_optimizations)

pkgname=chromium-clang-avx2-bin
_upstream_name=chromium-browser-unstable
pkgver=159.0.8134.0
_revision=r1731901
_commit=
pkgrel=1
pkgdesc="Chromium unstable compiled w/ Clang, PGO, ThinLTO, AVX2 (No Sync, WebRTC, Widevine)"
arch=('x86_64')
url="https://github.com/RobRich999/Chromium_Clang"
license=('BSD')
depends=('alsa-lib' 'at-spi2-core' 'cairo' 'expat' 'glib2' 'gtk3' 'libdrm'
  'libx11' 'libxcb' 'libxcomposite' 'libxdamage' 'libxext' 'libxfixes'
  'libxkbcommon' 'libxrandr' 'mesa' 'nspr' 'nss' 'pango')
makedepends=('rpm-tools')
provides=("chromium" "$_upstream_name")
conflicts=("chromium" "$_upstream_name")
source=("https://github.com/RobRich999/Chromium_Clang/releases/download/v${pkgver}-${_revision}${_commit}-linux64-rpm-avx2/${_upstream_name}-${pkgver}-1.${CARCH}.rpm")
sha256sums=('df5476b5ec5a0744bab2673a23206a3fa609c7831da4869c698abf9a288aed71')

prepare() {
  cd "$srcdir"
  rpm2cpio "${_upstream_name}-${pkgver}-1.${CARCH}.rpm" | cpio -idmv
}

package() {
  cd "$srcdir"
  for dir in opt usr etc; do
    if [ -d "$dir" ]; then
      install -d "$pkgdir/$dir"
      cp -a "$dir/"* "$pkgdir/$dir/"
    fi
  done

  _desktop_file="$pkgdir/usr/share/applications/${_upstream_name}.desktop"
  if [[ -f "$_desktop_file" ]]; then
    sed -i 's/^Name=.*/Name=Chromium Clang AVX2/' "$_desktop_file"
    sed -i 's/^Icon=.*/Icon=chromium/' "$_desktop_file"
    mv "$_desktop_file" "$pkgdir/usr/share/applications/${pkgname}.desktop"
  fi

  chmod -R u=rwX,go=rX "$pkgdir/"
}
