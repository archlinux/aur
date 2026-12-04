# Maintainer: Attilio Greco
pkgname=eguard-bin
pkgver=0.1.0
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
sha256sums_x86_64=('2efe27a4a3fb48dd72d81ebe18dadcaf6441cb8dd2f5fbb9d22e98508852a85d')
sha256sums_aarch64=('f82932e25c3ffe3b6dd934ec5ec5b4f43166c23f9df5d923c954c68ddbe48d9e')

package() {
  install -Dm755 eguard "$pkgdir/usr/bin/eguard"
  install -Dm644 eguard.service "$pkgdir/usr/lib/systemd/user/eguard.service"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
