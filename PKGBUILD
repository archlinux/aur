# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=tuitree-bin
pkgver=0.1.0
pkgrel=1
pkgdesc="Terminal dashboard for Git worktrees and their GitHub pull requests"
arch=('x86_64' 'aarch64')
url="https://github.com/8thlyr/tuitree"
license=('MIT')
depends=('git' 'glibc')
optdepends=('github-cli: show pull requests')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/tuitree-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/tuitree-v${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('66c0f4c1a0b9a71b4810f9aaf949e59d1c88757464df856cfe4b6bc410bbbe7d')
sha256sums_aarch64=('04645eb4c28391b3bed53ef8f3cacc713a6513d18024039ba03817124418b4ef')

package() {
  cd "tuitree-v${pkgver}-${CARCH}-unknown-linux-gnu"
  install -Dm755 "tuitree" -t "${pkgdir}/usr/bin"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
