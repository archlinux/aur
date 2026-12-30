# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=matrix-rat-bin
pkgver=1.9.5
pkgrel=1
pkgdesc="End-to-end encrypted Matrix client with mouse support"
arch=('x86_64' 'aarch64')
url="https://github.com/tylerstyle/matrix-rat"
license=('Apache-2.0')
depends=('glibc' 'hicolor-icon-theme' 'libgcc')
optdepends=('mpv: play audio and voice messages'
            'ffmpeg: record voice messages'
            'opus-tools: encode voice messages'
            'xdg-utils: open links')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/matrix-rat-${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/matrix-rat-${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('b644b7c68e6d9de17ce3afe39f002b37626cd33c2e823a587beb31d6057e5b1d')
sha256sums_aarch64=('3663cf255a484a4950bbf7142d9df7bf32a2b8adfb8d56c1e31ad86f8ce1d933')

package() {
  cd "matrix-rat-${pkgver}-${CARCH}-unknown-linux-gnu"
  install -Dm755 "matrix-rat" -t "${pkgdir}/usr/bin"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "NOTICE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
  install -Dm644 docs/*.md -t "${pkgdir}/usr/share/doc/${pkgname}"
  install -Dm644 "share/matrix-rat.desktop" -t "${pkgdir}/usr/share/applications"
  install -Dm644 "share/icon.svg" "${pkgdir}/usr/share/icons/hicolor/scalable/apps/matrix-rat.svg"
  install -Dm644 "share/icon-256.png" "${pkgdir}/usr/share/icons/hicolor/256x256/apps/matrix-rat.png"
}
