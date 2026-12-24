# Maintainer: Anomaly <releases@anoma.ly>
pkgname=thorn-cli-bin
pkgver=0.3.14
pkgrel=1
pkgdesc='Package manager and build system with JavaScript recipes'
arch=('x86_64')
url='https://github.com/anomalyco/thorn'
license=('LicenseRef-proprietary')
provides=("thorn=$pkgver")
conflicts=('thorn')
options=('!strip' '!debug')
source=('https://github.com/anomalyco/thorn/releases/download/v0.3.14/thorn-0.3.14-linux-x64.tar.gz')
sha256sums=('94f187fe878322de539ce9f6b3345e7c5134b647170033585c8d47e0166295ed')

package() {
    install -Dm755 "thorn-0.3.14-linux-x64/thorn" "$pkgdir/usr/bin/thorn"
    install -Dm644 "thorn-0.3.14-linux-x64/THIRD_PARTY.md" "$pkgdir/usr/share/licenses/thorn-cli-bin/THIRD_PARTY.md"
}
