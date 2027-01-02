# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=lazyslurm-bin
pkgver=0.5.2
pkgrel=1
pkgdesc="A lazygit-style terminal UI"
arch=('x86_64')
url="https://github.com/hill/lazyslurm"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/hill/lazyslurm/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/lazyslurm-x86_64-unknown-linux-gnu.tar.gz")
sha256sums=('77c8c6c9c240fabdf5e323c26ce10b5402fdcf9f2446924d2caf6b411dab0eb3')
sha256sums_x86_64=('7ee67ff98dc50d3a76daddf8bcd01ad0346b2f1881cf26038f35092f3a35d373')

package() {
  install -Dm755 "lazyslurm" "${pkgdir}/usr/bin/lazyslurm"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
