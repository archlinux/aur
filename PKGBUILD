# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=firefox-extension-atria-rc
pkgver=0.6.0
pkgrel=1
pkgdesc="Minimal new tab page for Firefox with sandboxed plugins (pre-release)"
arch=('any')
url="https://github.com/Panahifarah/atria"
license=('MIT' 'OFL-1.1')
provides=("firefox-extension-atria=${pkgver}")
conflicts=('firefox-extension-atria')
groups=('firefox-addons')
depends=('firefox')
makedepends=('nodejs' 'npm' 'zip')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('942e15af5f7054bf14e3e28131f6cc20397fbeed29456cff44f6b134f1b80a0d')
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
