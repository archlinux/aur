# Maintainer: Adler Dias <adlersd@gmail.com>
pkgname=rustman-bin
pkgver=0.4.1dev53
_tag="v0.4.1-dev.53"
pkgrel=1
pkgdesc="Native, lightweight, open-source API testing desktop client built in Rust"
arch=('x86_64' 'aarch64')
url="https://github.com/rust-man-org/rustman"
license=('MIT')
depends=(
  'glibc'
  'gcc-libs'
  'zlib'
  'hicolor-icon-theme'
)
provides=('rustman')
conflicts=('rustman')
options=('!strip' '!debug')

source=(
  "${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/rust-man-org/rustman/${_tag}/LICENSE"
)
source_x86_64=(
  "${pkgname}-${pkgver}-x86_64.tar.gz::https://github.com/rust-man-org/rustman/releases/download/${_tag}/rustman-linux-x86_64.tar.gz"
)
source_aarch64=(
  "${pkgname}-${pkgver}-aarch64.tar.gz::https://github.com/rust-man-org/rustman/releases/download/${_tag}/rustman-linux-aarch64.tar.gz"
)

sha256sums=('db76917f96986f1af108c96de2a8512c569ced7c743551d5abf8748890a3d593')
sha256sums_x86_64=('b72e19dfe3c41699de5f51759977e8030c58f5f5ea35cb2210d398cc975bcf74')
sha256sums_aarch64=('8c0456b93d46312efb45b57f67345180569e65860e74d39e370bb3a911525995')

package() {
  install -Dm755 "${srcdir}/rustman/rustman" \
    "${pkgdir}/usr/bin/rustman"
  install -Dm644 "${srcdir}/rustman/io.github.animeshchaudhri.rustman.desktop" \
    "${pkgdir}/usr/share/applications/io.github.animeshchaudhri.rustman.desktop"
  install -Dm644 "${srcdir}/rustman/icon.png" \
    "${pkgdir}/usr/share/icons/hicolor/256x256/apps/io.github.animeshchaudhri.rustman.png"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
