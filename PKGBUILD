# Maintainer: István Molnár <molnaristvan81@proton.me>

pkgname=litunes-gui-bin
_pkgname=litunes-gui
pkgver=0.1.0
pkgrel=1
pkgdesc="Native Linux desktop GUI for LiTunes (iOS manager, e-book reader, media, backups & iCloud)"
arch=('x86_64')
url="https://github.com/molnari811023/LiTunes-GUI"
license=('GPL-3.0-or-later')
depends=(
  'litunes-bin>=0.3.3'
  'webkit2gtk-4.1'
  'gtk3'
  'libsoup3'
  'glib2'
  'glibc'
  'gcc-libs'
  'mpv'
  'ffmpeg'
  'unzip'
  'curl'
)
optdepends=(
  'mpv-mpris: MPRIS2 desktop media controls for mpv video playback'
)
install=litunes-gui.install
provides=('litunes-gui')
conflicts=('litunes-gui' 'litunes-gui-git')
options=('!strip')
source=("${_pkgname}-v${pkgver}-x86_64-linux.tar.gz::${url}/releases/download/v${pkgver}/${_pkgname}-v${pkgver}-x86_64-linux.tar.gz")
sha256sums=('5c05f811cd09d03355e2b464f12eb586c106836bcffbe55d6961966039e03299')

package() {
  cd "${srcdir}/${_pkgname}-${pkgver}"

  install -Dm755 litunes-gui "${pkgdir}/usr/bin/litunes-gui"
  install -Dm644 litunes-gui.desktop "${pkgdir}/usr/share/applications/litunes-gui.desktop"

  install -Dm644 icons/32x32.png "${pkgdir}/usr/share/icons/hicolor/32x32/apps/litunes-gui.png"
  install -Dm644 icons/64x64.png "${pkgdir}/usr/share/icons/hicolor/64x64/apps/litunes-gui.png"
  install -Dm644 icons/128x128.png "${pkgdir}/usr/share/icons/hicolor/128x128/apps/litunes-gui.png"
  install -Dm644 icons/128x128@2x.png "${pkgdir}/usr/share/icons/hicolor/256x256/apps/litunes-gui.png"
  install -Dm644 icons/icon.png "${pkgdir}/usr/share/icons/hicolor/512x512/apps/litunes-gui.png"
  install -Dm644 icons/icon.png "${pkgdir}/usr/share/pixmaps/litunes-gui.png"

  install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
