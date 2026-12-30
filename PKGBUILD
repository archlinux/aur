# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=firefox-extension-atria-rc
pkgver=0.7.0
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
sha256sums=('74ac8464a9f32bdf164d339ef4d89ace828dbe50a80bac549919148e1cb72e39')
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
