pkgname=hyprlab-mote-bin
pkgver=1.8.0
pkgrel=1
pkgdesc="GNOME-native RDP and VNC client (binary release)"
arch=('x86_64')
url="https://github.com/hyprlab/mote"
license=('AGPL-3.0-or-later')
depends=(
  'cairo'
  'glib2'
  'glibc'
  'graphene'
  'gtk4>=4.18'
  'libadwaita>=1.7'
  'libgcc'
  'zlib'
)
optdepends=(
  'libpulse: sound and microphone support'
  'openh264: H.264 video decoding'
  'openssl-3: anonymous TLS for VNC'
  'opus: Opus audio decoding'
  'org.freedesktop.secrets: password storage'
)
provides=("hyprlab-mote=${pkgver}")
conflicts=('hyprlab-mote' 'hyprlab-mote-git')
options=('!debug' '!strip')
_release="https://github.com/hyprlab/mote/releases/download/v${pkgver}"
source=("${_release}/mote_${pkgver}-1_amd64.deb")
sha256sums=('f9da0f9ffae819878255e66f4380487015e8a33065faea9b475c8a3e6ff544e3')

prepare() {
  bsdtar -xf data.tar.* usr/bin/mote usr/share/{applications,icons,locale,metainfo}
  sed -i 's/^Exec=mote$/Exec=hyprlab-mote/' usr/share/applications/co.hyprlab.Mote.desktop
}

package() {
  install -Dm755 usr/bin/mote "${pkgdir}/usr/bin/hyprlab-mote"
  cp -R usr/share "${pkgdir}/usr/"
}
