# Maintainer: Alex Meridian <alex@example.com>
pkgname=msga-bin
pkgver=2026.12.13
pkgrel=1
pkgdesc='Fast, lightweight native Slack client (pre-built static binary)'
arch=('x86_64')
url='https://github.com/punarinta/make-slack-great-again'
license=('GPL-3.0-only')
optdepends=('hicolor-icon-theme: icon theme directory support')
provides=('msga')
conflicts=('msga' 'msga-git')
options=('!strip')
install=msga-bin.install
source=(
  "${pkgname}-${pkgver}::${url}/releases/download/2026-12-13/msga-linux-x86_64"
  "make-slack-great-again-2026-12-13.tar.gz::${url}/archive/refs/tags/2026-12-13.tar.gz"
)
sha256sums=(
  'b243c1df29b2e96646e1fbed89a38ac9ca4139664929825fdcd7f4f089ba7d7a'
  '0795b12241343d2d2a9f5b968cc5f1eb447af6936b987159a89f10d51cab299a'
)

package() {
  local srcroot="$srcdir/make-slack-great-again-2026-12-13"

  install -Dm755 "${srcdir}/${pkgname}-${pkgver}" \
    "$pkgdir/usr/bin/msga"

  install -Dm644 "$srcroot/gfx/msga.desktop" \
    "$pkgdir/usr/share/applications/msga.desktop"

  install -Dm644 "$srcroot/gfx/icon.svg" \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/msga.svg"

  install -Dm644 "$srcroot/LICENSE" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

  if [ -f "$srcroot/THIRD_PARTY_LICENSES" ]; then
    install -Dm644 "$srcroot/THIRD_PARTY_LICENSES" \
      "$pkgdir/usr/share/licenses/$pkgname/THIRD_PARTY_LICENSES"
  fi
}

