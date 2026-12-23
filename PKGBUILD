# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=chromium-extension-atria-rc
pkgver=0.4.2
pkgrel=1
pkgdesc="Minimal new tab page for Chromium, Chrome and Brave with sandboxed plugins (pre-release)"
arch=('any')
url="https://github.com/Panahifarah/atria"
license=('MIT' 'OFL-1.1')
provides=("chromium-extension-atria=${pkgver}")
conflicts=('chromium-extension-atria')
makedepends=('chromium' 'nodejs' 'npm')
optdepends=('chromium: browser to use the extension in'
            'google-chrome: browser to use the extension in'
            'brave: browser to use the extension in')
# atria.pem is not a secret. The browser derives the id of the extension from it, and user data
# belongs to that id, so every build has to use the same key. It is not used anywhere else.
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz"
        "atria.pem")
sha256sums=('d6cd6b41abb936a24b51aeead73fded697ff335c71336e1913728d6eea4f5555'
            '52451bdc0d713cc97b5113af6fec0341d8ffee56d80bf86962c288395831b144')
_id="dnkcncmhlpeibgdlogghomcpckcljnfn"

prepare() {
  cd "atria-${pkgver}"
  npm ci --cache "${srcdir}/npm-cache" --ignore-scripts --no-audit --no-fund
}

build() {
  cd "atria-${pkgver}"
  node scripts/build.mjs --target=chromium
  find dist/chromium -exec touch -h -d "@${SOURCE_DATE_EPOCH}" {} +
  chromium --user-data-dir="${srcdir}/chromium-profile" \
    --pack-extension="${PWD}/dist/chromium" --pack-extension-key="${srcdir}/atria.pem"
  printf '{\n  "external_crx": "/usr/lib/%s/atria.crx",\n  "external_version": "%s"\n}\n' \
    "${pkgname}" "${pkgver}" > "dist/${_id}.json"
}

check() {
  cd "atria-${pkgver}"
  npm test
}

package() {
  cd "atria-${pkgver}"
  install -Dm644 dist/chromium.crx "${pkgdir}/usr/lib/${pkgname}/atria.crx"
  install -Dm644 "dist/${_id}.json" -t "${pkgdir}/usr/share/chromium/extensions"
  install -Dm644 "dist/${_id}.json" -t "${pkgdir}/usr/share/google-chrome/extensions"
  install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
  local font
  for font in node_modules/@fontsource-variable/*; do
    install -Dm644 "${font}/LICENSE" \
      "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.font-${font##*/}"
  done
}
