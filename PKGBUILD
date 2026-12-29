# Maintainer: Anomaly <releases@anoma.ly>
pkgname=thorn-cli-bin
pkgver=0.3.16
pkgrel=1
pkgdesc='Package manager and build system with JavaScript recipes'
arch=('x86_64' 'aarch64')
url='https://github.com/anomalyco/thorn'
license=('LicenseRef-proprietary')
provides=("thorn=$pkgver")
conflicts=('thorn')
options=('!strip' '!debug')
source_x86_64=('https://github.com/anomalyco/thorn/releases/download/v0.3.16/thorn-0.3.16-linux-x64.tar.gz')
sha256sums_x86_64=('6bc5ba96904e40b0467b27c23c6d11917ee0e24f2fb4d4fd31b66e1c3ae3d2f2')
source_aarch64=('https://github.com/anomalyco/thorn/releases/download/v0.3.16/thorn-0.3.16-linux-arm64.tar.gz')
sha256sums_aarch64=('ebe23003b8b5dedb5d30db574f73a225119b657d7e511f06cfbb88f36b6e5df7')

package() {
    local dir="thorn-0.3.16-linux-x64"
    [[ $CARCH == aarch64 ]] && dir="thorn-0.3.16-linux-arm64"
    install -Dm755 "$dir/thorn" "$pkgdir/usr/bin/thorn"
    install -Dm644 "$dir/THIRD_PARTY.md" "$pkgdir/usr/share/licenses/thorn-cli-bin/THIRD_PARTY.md"
}
