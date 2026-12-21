# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=nori-bin
pkgver=1.3.7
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
sha256sums_x86_64=('51e91afb7d2083c788b354d48cc2a5b4a2bcd8cd0d12fd5e1c7725846c0ab407')
sha256sums_aarch64=('2e3f7a84143dae2e8b17786a1e6f249224a616a5fb5736075e4efb5aa83a52da')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="nori-cli-${pkgver}-linux-x86_64" ;;
    aarch64) _dir="nori-cli-${pkgver}-linux-aarch64" ;;
  esac
  install -Dm755 "${_dir}/nori-cli" "${pkgdir}/usr/bin/nori-cli"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
