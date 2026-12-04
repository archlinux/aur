# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=rustcord-bin
_pkgname=rustcord
pkgver=0.4.39
pkgrel=1
pkgdesc="Unofficial lightweight native Discord client written in Rust"
arch=('x86_64')
url="https://github.com/VRonGitHub/RustCord"
license=('PolyForm-Noncommercial-1.0.0')
depends=('alsa-lib' 'dbus' 'glib2' 'glibc' 'gtk3' 'hicolor-icon-theme' 'libgcc' 'libglvnd' 'libsoup3'
         'libstdc++' 'libx11' 'libxcb' 'libxcursor' 'libxi' 'libxkbcommon' 'libxkbcommon-x11' 'libxrender'
         'openssl-3' 'webkit2gtk-4.1')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
source_x86_64=("${_pkgname}-${pkgver}-x86_64.tar.gz::${url}/releases/download/v${pkgver}/RustCord-${pkgver}-linux-x86_64.tar.gz")
sha256sums_x86_64=('7379358d785be7da71a7c7cf575eabbd92ee01f012eacbadf54241a9a7dafb09')

package() {
  cd "RustCord-${pkgver}-linux-x86_64"
  install -Dm755 rustcord -t "${pkgdir}/usr/bin"
  install -Dm644 rustcord.desktop -t "${pkgdir}/usr/share/applications"
  install -Dm644 rustcord.png "${pkgdir}/usr/share/icons/hicolor/256x256/apps/rustcord.png"
  install -Dm644 THIRD_PARTY_NOTICES.md -t "${pkgdir}/usr/share/doc/${pkgname}"
  install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
