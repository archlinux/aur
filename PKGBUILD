pkgname=hyprlab-mote-bin
pkgver=1.7.0
pkgrel=1
pkgdesc="GNOME remote desktop client for RDP and VNC (upstream binary)"
arch=('x86_64' 'aarch64')
url="https://mote.hyprlab.co/"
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
source_x86_64=("${_release}/mote_${pkgver}-1_amd64.deb")
source_aarch64=("${_release}/mote_${pkgver}-1_arm64.deb")
sha256sums_x86_64=('ef5d01677a0a93d5cfaada58bbee3de63b0e058ea1e8d8a0c8e95b03fef33a72')
sha256sums_aarch64=('9c541342c4bae49cce22386678a41a73728e7220d6e43ad6035449f9b3ce8cb2')

prepare() {
  bsdtar -xf data.tar.* usr/bin/mote usr/share/{applications,icons,locale,metainfo}
  sed -i 's/^Exec=mote$/Exec=hyprlab-mote/' usr/share/applications/co.hyprlab.Mote.desktop
}

package() {
  install -Dm755 usr/bin/mote "${pkgdir}/usr/bin/hyprlab-mote"
  cp -R usr/share "${pkgdir}/usr/"
}
