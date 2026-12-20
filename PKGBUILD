# Maintainer: István Molnár <molnaristvan81@proton.me>

pkgname=litunes-bin
_pkgname=litunes
pkgver=0.3.0
pkgrel=2
pkgdesc="iOS/iPhone/iPad manager (iTunes/iMazing alternative): USB/Wi-Fi, AirPlay, iCloud"
arch=('x86_64')
url="https://github.com/molnari811023/LiTunes"
license=('GPL-3.0-or-later')
depends=(
  'gcc-libs'
  'glibc'
  'usbmuxd'
  'fuse3'
  'ffmpeg'
  'xdg-utils'
  'gstreamer'
  'gst-libav'
  'gst-plugins-base'
  'gst-plugins-good'
  'gst-plugins-bad-libs'
  'avahi'
  'gphoto2'
  'icloud-rs-bin'
)
install=litunes.install
provides=('litunes' 'litunes-tui')
conflicts=('litunes' 'litunes-git')
options=('!strip')
source=("${_pkgname}-v${pkgver}-x86_64-linux.tar.gz::${url}/releases/download/v${pkgver}/${_pkgname}-v${pkgver}-x86_64-linux.tar.gz")
sha256sums=('50fd21cb350e98219cfff28b461d5fa9a884a1874dd01bd1b439a77511919d3c')

package() {
  cd "${srcdir}/${_pkgname}-${pkgver}"

  install -Dm755 litunes-tui "${pkgdir}/usr/bin/litunes-tui"
  install -Dm755 litunes "${pkgdir}/usr/bin/litunes"

  install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  install -Dm644 feature_list.md "${pkgdir}/usr/share/doc/${pkgname}/feature_list.md"
  install -Dm644 CHANGELOG.md "${pkgdir}/usr/share/doc/${pkgname}/CHANGELOG.md"
  install -Dm644 docs/CLI.md "${pkgdir}/usr/share/doc/${pkgname}/CLI.md"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 THIRD_PARTY_LICENSES.txt "${pkgdir}/usr/share/licenses/${pkgname}/THIRD_PARTY_LICENSES.txt"
}
