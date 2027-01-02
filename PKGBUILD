# Maintainer: Anomaly <releases@anoma.ly>
pkgname=thorn-cli-bin
pkgver=0.3.18
pkgrel=1
pkgdesc='Package manager and build system with JavaScript recipes'
arch=('x86_64' 'aarch64')
url='https://github.com/anomalyco/thorn'
license=('LicenseRef-proprietary')
provides=("thorn=$pkgver")
conflicts=('thorn')
options=('!strip' '!debug')
source_x86_64=('https://github.com/anomalyco/thorn/releases/download/v0.3.18/thorn-0.3.18-linux-x64.tar.gz')
sha256sums_x86_64=('2a8f25960b9fbfbad70aae9043873024a12d984d596e776a66d5540ea37ac033')
source_aarch64=('https://github.com/anomalyco/thorn/releases/download/v0.3.18/thorn-0.3.18-linux-arm64.tar.gz')
sha256sums_aarch64=('4abed0b23ce01f577ba23fe6138a0e259470a89f38617dfcfa346bcb23840b73')

package() {
    local dir="thorn-0.3.18-linux-x64"
    [[ $CARCH == aarch64 ]] && dir="thorn-0.3.18-linux-arm64"
    install -Dm755 "$dir/thorn" "$pkgdir/usr/bin/thorn"
    install -Dm644 "$dir/THIRD_PARTY.md" "$pkgdir/usr/share/licenses/thorn-cli-bin/THIRD_PARTY.md"
}
