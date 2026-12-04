# Maintainer: Attilio Greco
pkgname=eguard-bin
pkgver=0.2.1
pkgrel=1
pkgdesc='Polkit authentication agent with an egui interface (fork of iguard)'
arch=(x86_64 aarch64)
url='https://github.com/AttilioGreco/eguard'
license=(MIT GPL-3.0-or-later)
depends=(polkit glibc gcc-libs systemd-libs)
provides=(eguard)
conflicts=(eguard eguard-git)
options=(!debug)
_raw="https://raw.githubusercontent.com/AttilioGreco/eguard/v$pkgver"
source=("eguard.service::$_raw/packaging/systemd/eguard.service"
        "LICENSE::$_raw/LICENSE")
source_x86_64=("$url/releases/download/v$pkgver/eguard-v$pkgver-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("$url/releases/download/v$pkgver/eguard-v$pkgver-aarch64-unknown-linux-gnu.tar.gz")
sha256sums=('7287f05c58dbb8aa8e1734a2bfed16949ae53a51d12cdd13e64d8d8e402f1beb'
            '10910695b09aa3e8857cd9f984fac558796e7a701086b4317b3b7f46b66cadab')
sha256sums_x86_64=('f84401291d0ebad06cc53ecb6c195a626ce2b343f0796b807428ef52011d4984')
sha256sums_aarch64=('96a6241898c352998b1db4214f12cc1714e9bcacc33107aca57040eef2bdb1c0')

package() {
  install -Dm755 eguard "$pkgdir/usr/bin/eguard"
  install -Dm644 eguard.service "$pkgdir/usr/lib/systemd/user/eguard.service"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
