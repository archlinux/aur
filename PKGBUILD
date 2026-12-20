# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=firefox-extension-atria
pkgver=0.3.0
pkgrel=1
pkgdesc="Minimal new tab page for Firefox with sandboxed plugins"
arch=('any')
url="https://github.com/Panahifarah/atria"
license=('MIT' 'OFL-1.1')
groups=('firefox-addons')
depends=('firefox')
makedepends=('nodejs' 'npm' 'zip')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('544a31e7433ac5ea38b84b8a6e0809ca804cfa59f016e646dad733be4e1f95ae')
_id="atria@panahifarah.github.io"

prepare() {
  cd "atria-${pkgver}"
  npm ci --cache "${srcdir}/npm-cache" --ignore-scripts --no-audit --no-fund
}

build() {
  cd "atria-${pkgver}"
  node scripts/build.mjs --target=firefox
  cd dist/firefox
  find . -exec touch -h -d "@${SOURCE_DATE_EPOCH}" {} +
  find . -type f | LC_ALL=C sort | TZ=UTC zip -q -X -@ ../atria.xpi
}

check() {
  cd "atria-${pkgver}"
  npm test
}

package() {
  cd "atria-${pkgver}"
  install -Dm644 dist/atria.xpi "${pkgdir}/usr/lib/firefox/browser/extensions/${_id}.xpi"
  install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
  local font
  for font in node_modules/@fontsource-variable/*; do
    install -Dm644 "${font}/LICENSE" \
      "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.font-${font##*/}"
  done
}
