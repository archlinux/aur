# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=dir2opds-bin
pkgver=1.12.5
pkgrel=1
pkgdesc="Self-hosted OPDS ebook server for any folder"
arch=('x86_64' 'aarch64')
url="https://github.com/dubyte/dir2opds"
license=('GPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/dir2opds_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/dir2opds_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('cdba1c845d0e86681d432d42f3c50992b0509d939783613c88e06f41d7c6b9df')
sha256sums_aarch64=('eabb60e2cd6a1f111ee2e99bd13797d735b5611ed9ac081fa918a3be9fba6671')

package() {
  install -Dm755 "dir2opds" "${pkgdir}/usr/bin/dir2opds"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
