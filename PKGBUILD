# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=nori-bin
pkgver=1.2.1
pkgrel=1
pkgdesc="Music player for Navidrome, Subsonic, YouTube Music and SoundCloud"
arch=('x86_64' 'aarch64')
url="https://github.com/norifm/nori"
license=('AGPL-3.0-only')
depends=('alsa-lib' 'cairo' 'dbus' 'gdk-pixbuf2' 'glib2' 'glibc' 'gtk3' 'libgcc' 'libsoup3' 'webkit2gtk-4.1')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/nori-cli-${pkgver}-linux-x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/nori-cli-${pkgver}-linux-aarch64.tar.gz")
sha256sums_x86_64=('f3391eb3866845326adda77593069820210c3436f6746096498bace909c46c62')
sha256sums_aarch64=('776b2f4abe1d4e578ca87677f67a03e016adb9b0b55b50d74e955bbe2b7c962b')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="nori-cli-${pkgver}-linux-x86_64" ;;
    aarch64) _dir="nori-cli-${pkgver}-linux-aarch64" ;;
  esac
  install -Dm755 "${_dir}/nori-cli" "${pkgdir}/usr/bin/nori-cli"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
