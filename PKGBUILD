# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=branchbox-bin
_pkgname=branchbox
pkgver=0.13.4
pkgrel=1
pkgdesc="Parallel, isolated dev environments with real containers and databases for humans and AI coding agents"
arch=('x86_64' 'aarch64')
url="https://github.com/branchbox/branchbox"
license=('MIT')
depends=('glibc' 'libgcc' 'bash')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${_pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/branchbox-${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${_pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/branchbox-${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('2ad796b53269c8af599a27ce508d2dcfda0772e91caba1b1b345229cfcd335eb')
sha256sums_aarch64=('de5a1d12d53f999c7e8841cc759bc6db81a5650dfc6ca3a6af5dcdac9c9d5847')

package() {
  cd "branchbox-${pkgver}-${CARCH}-unknown-linux-gnu"
  install -Dm755 branchbox branchbox-local-vm -t "${pkgdir}/usr/bin/"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 README.md CHANGELOG.md -t "${pkgdir}/usr/share/doc/${pkgname}/"
}
