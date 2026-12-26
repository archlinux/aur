# Maintainer: Anomaly <releases@anoma.ly>
pkgname=thorn-cli-bin
pkgver=0.3.15
pkgrel=1
pkgdesc='Package manager and build system with JavaScript recipes'
arch=('x86_64')
url='https://github.com/anomalyco/thorn'
license=('LicenseRef-proprietary')
provides=("thorn=$pkgver")
conflicts=('thorn')
options=('!strip' '!debug')
source=('https://github.com/anomalyco/thorn/releases/download/v0.3.15/thorn-0.3.15-linux-x64.tar.gz')
sha256sums=('d8e01236f9551206cd42074255735195b0f05c5ca7e0b5e58d6dfa4f3cee79e9')

package() {
    install -Dm755 "thorn-0.3.15-linux-x64/thorn" "$pkgdir/usr/bin/thorn"
    install -Dm644 "thorn-0.3.15-linux-x64/THIRD_PARTY.md" "$pkgdir/usr/share/licenses/thorn-cli-bin/THIRD_PARTY.md"
}
