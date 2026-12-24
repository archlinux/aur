pkgname=firefox-extension-agent-f-git
pkgver=0.5.7.r1.g0fd0d47
pkgrel=1
pkgdesc="Let AI agents work in your running Firefox (git version)"
arch=('any')
url="https://github.com/drubino-mozilla/agent-f"
license=('MPL-2.0')
groups=('firefox-addons')
depends=('firefox>=140' 'agent-f')
makedepends=('git' 'python')
provides=("firefox-extension-agent-f=${pkgver}")
conflicts=('firefox-extension-agent-f' 'firefox-extension-agent-f-bin')
source=("git+${url}.git#branch=main")
sha256sums=('SKIP')

pkgver() {
  cd agent-f
  git describe --long --tags --abbrev=7 | sed -E 's/^v//;s/-([0-9]+)-g/.r\1.g/'
}

build() {
  cd agent-f
  python tools/build_xpi.py
}

package() {
  cd agent-f
  install -Dm644 dist/agent-f-*.xpi "${pkgdir}/usr/lib/firefox/browser/extensions/agent-f@drubino-mozilla.github.io.xpi"
}
