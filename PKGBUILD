pkgname=firefox-extension-agent-f
pkgver=0.5.7
pkgrel=1
pkgdesc="Let AI agents work in your running Firefox"
arch=('any')
url="https://github.com/drubino-mozilla/agent-f"
license=('MPL-2.0')
groups=('firefox-addons')
depends=('firefox>=140' 'agent-f')
makedepends=('python')
conflicts=('firefox-extension-agent-f-git' 'firefox-extension-agent-f-bin')
source=("${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('72e822d67ffec1a0b398d248b5c7c02546a4b569a26aa7681014499d8b1cf813')

build() {
  cd "agent-f-${pkgver}"
  python tools/build_xpi.py
}

package() {
  cd "agent-f-${pkgver}"
  install -Dm644 dist/agent-f-*.xpi "${pkgdir}/usr/lib/firefox/browser/extensions/agent-f@drubino-mozilla.github.io.xpi"
}
