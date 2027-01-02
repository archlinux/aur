# Maintainer: Rotko Networks <ops@rotko.net>
pkgname=gamb-bin
pkgver=0.2.2
pkgrel=1
pkgdesc="Local, zero-Python coding & ensemble agent harness with OS-level sandboxing (bwrap + Landlock + seccomp) and zish"
arch=('x86_64')
url="https://github.com/rotkonetworks/gamb"
license=('Apache-2.0')
depends=('glibc' 'gcc-libs')
optdepends=(
  'bubblewrap: OS-level bwrap sandboxing'
  'zish: POSIX/bash shell and feat runtime (https://github.com/rotkonetworks/zish)'
)
provides=('gamb')
conflicts=('gamb')
options=('!strip')
source=(
  "gamb-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz::https://github.com/rotkonetworks/gamb/releases/download/v${pkgver}/gamb-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz"
  "gamb-v${pkgver}-LICENSE::https://raw.githubusercontent.com/rotkonetworks/gamb/v${pkgver}/LICENSE"
)
sha256sums=(
  '6c4a355eee9d71979683a879cf7f4c223573dabcc4b29db7b28b8d7356c42a3e'
  'cfc7749b96f63bd31c3c42b5c471bf756814053e847c10f3eb003417bc523d30'
)

package() {
  install -Dm755 "${srcdir}/gamb" "${pkgdir}/usr/bin/gamb"
  install -Dm755 "${srcdir}/gamb-mcp" "${pkgdir}/usr/bin/gamb-mcp"
  install -Dm755 "${srcdir}/glimmer-watch" "${pkgdir}/usr/bin/glimmer-watch"
  install -Dm755 "${srcdir}/glimmer-bench" "${pkgdir}/usr/bin/glimmer-bench"
  install -Dm644 "${srcdir}/gamb-v${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
