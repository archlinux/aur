# Maintainer: Anomaly <releases@anoma.ly>
pkgname=thorn-cli-bin
pkgver=0.3.17
pkgrel=1
pkgdesc='Package manager and build system with JavaScript recipes'
arch=('x86_64' 'aarch64')
url='https://github.com/anomalyco/thorn'
license=('LicenseRef-proprietary')
provides=("thorn=$pkgver")
conflicts=('thorn')
options=('!strip' '!debug')
source_x86_64=('https://github.com/anomalyco/thorn/releases/download/v0.3.17/thorn-0.3.17-linux-x64.tar.gz')
sha256sums_x86_64=('ee119c1e33a457f78c67d88e27e88cc2e0791bf9e9f9fd18119ec7fe60f94c70')
source_aarch64=('https://github.com/anomalyco/thorn/releases/download/v0.3.17/thorn-0.3.17-linux-arm64.tar.gz')
sha256sums_aarch64=('2d36e8a12e9abe447819e2cac5ea767c10625f1c01f9a5a77a2cbcb3d42447d8')

package() {
    local dir="thorn-0.3.17-linux-x64"
    [[ $CARCH == aarch64 ]] && dir="thorn-0.3.17-linux-arm64"
    install -Dm755 "$dir/thorn" "$pkgdir/usr/bin/thorn"
    install -Dm644 "$dir/THIRD_PARTY.md" "$pkgdir/usr/share/licenses/thorn-cli-bin/THIRD_PARTY.md"
}
