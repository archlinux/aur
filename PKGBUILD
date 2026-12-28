# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=branchbox-bin
_pkgname=branchbox
pkgver=0.14.0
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
sha256sums_x86_64=('31611f744617b761c3ee050ac285a0e14a0dc2195922986a0337f9af4854606b')
sha256sums_aarch64=('5b78ae13323235df43bc212c771a77b61e4b31ad0f7790d3cf467fcb1c8771b0')

package() {
  cd "branchbox-${pkgver}-${CARCH}-unknown-linux-gnu"
  install -Dm755 branchbox branchbox-local-vm -t "${pkgdir}/usr/bin/"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 README.md CHANGELOG.md -t "${pkgdir}/usr/share/doc/${pkgname}/"
}
