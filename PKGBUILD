# Maintainer: Joey Eamigh <55670930+JoeyEamigh@users.noreply.github.com>

pkgname=bridgething-bin
pkgver=0.17.2
pkgrel=1
pkgdesc='Desktop companion app for Spotify Car Things running bridgething'
arch=('x86_64' 'aarch64')
url='https://bridgething.com'
license=('MIT' 'LGPL-2.1-or-later')
depends=(
  'cairo'
  'dbus'
  'gdk-pixbuf2'
  'glib2'
  'glibc'
  'gtk3'
  'hicolor-icon-theme'
  'libayatana-appindicator'
  'libgcc'
  'libsoup3'
  'libstdc++'
  'webkit2gtk-4.1'
)
optdepends=(
  'geoclue: host location for the car thing'
  'networkmanager: online and offline edges'
  'pipewire-pulse: host volume control and local playback'
  'speech-dispatcher: spoken voice replies'
)
provides=('bridgething')
conflicts=('bridgething')
options=('!strip' '!debug')
source=('LICENSE')
source_x86_64=("https://ota.bridgething.com/desktop/stable/${pkgver}/linux-x86_64/bridgething_0.17.2_amd64.deb")
source_aarch64=("https://ota.bridgething.com/desktop/stable/${pkgver}/linux-aarch64/bridgething_0.17.2_arm64.deb")
sha256sums=('802df6ea3d914b486937606ee9465bf2d9d00a1cf5f6d217cc3806549e428e9c')
sha256sums_x86_64=('5e11ba6cce9c0d74d91fe972a02c340998757f4e888c301994c23b9b1e30414d')
sha256sums_aarch64=('0e6a874307db89f8978e55ddb5c72e298486be4344a2b7d9be19efe468bcf6ae')

package() {
  bsdtar -xf data.tar.* -C "${pkgdir}"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  ln -s /usr/lib/bridgething/licenses/bridgething-ffmpeg-NOTICE.txt \
    "${pkgdir}/usr/share/licenses/${pkgname}/bridgething-ffmpeg-NOTICE.txt"
}
