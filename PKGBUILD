pkgname=firefox-extension-agent-f-bin
pkgver=0.5.7
pkgrel=1
pkgdesc="Let AI agents work in your running Firefox (binary release)"
arch=('any')
url="https://github.com/drubino-mozilla/agent-f"
license=('MPL-2.0')
groups=('firefox-addons')
depends=('firefox>=140' 'agent-f')
provides=("firefox-extension-agent-f=${pkgver}")
conflicts=('firefox-extension-agent-f' 'firefox-extension-agent-f-git')
source=("${url}/releases/download/v${pkgver}/agent-f-${pkgver}.xpi")
noextract=("agent-f-${pkgver}.xpi")
sha256sums=('cb72b5cef5e4e002fd6a5773dd294d95562ee13944750fe4fd6bcc2c2b5049a9')

package() {
  install -Dm644 "agent-f-${pkgver}.xpi" "${pkgdir}/usr/lib/firefox/browser/extensions/agent-f@drubino-mozilla.github.io.xpi"
}
