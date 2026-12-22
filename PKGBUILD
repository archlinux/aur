pkgname=hyprlab-mote
pkgver=1.7.2
pkgrel=1
pkgdesc="GNOME-native RDP and VNC client"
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
makedepends=('cargo' 'gettext' 'pkgconf' 'rust>=1.94')
optdepends=(
  'libpulse: sound and microphone support'
  'openh264: H.264 video decoding'
  'openssl-3: anonymous TLS for VNC'
  'opus: Opus audio decoding'
  'org.freedesktop.secrets: password storage'
)
conflicts=('hyprlab-mote-bin' 'hyprlab-mote-git')
options=('!debug' '!lto')
source=("https://github.com/hyprlab/mote/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('590d4836cc203b1dcfc5d50511deecdd27a23f35f8063eb853a86150bccd4ced')

prepare() {
  cd "mote-${pkgver}"
  cargo fetch --locked --target "${CARCH}-unknown-linux-gnu"
  sed -i 's/^Exec=mote$/Exec=hyprlab-mote/' data/co.hyprlab.Mote.desktop
}

build() {
  cd "mote-${pkgver}"
  cargo build --release --frozen
  tools/build-locale.sh
  msgfmt --desktop --template=data/co.hyprlab.Mote.desktop -d po -o co.hyprlab.Mote.desktop
  msgfmt --xml --template=data/co.hyprlab.Mote.metainfo.xml -d po -o co.hyprlab.Mote.metainfo.xml
}

package() {
  cd "mote-${pkgver}"
  install -Dm755 target/release/mote "${pkgdir}/usr/bin/hyprlab-mote"
  install -Dm644 co.hyprlab.Mote.desktop -t "${pkgdir}/usr/share/applications"
  install -Dm644 co.hyprlab.Mote.metainfo.xml -t "${pkgdir}/usr/share/metainfo"
  cp -R po/.build "${pkgdir}/usr/share/locale"
  cd data
  local icon
  for icon in icons/hicolor/{256x256,512x512}/apps/co.hyprlab.Mote.png \
              icons/hicolor/scalable/apps/co.hyprlab.Mote.svg \
              icons/hicolor/symbolic/apps/co.hyprlab.Mote-symbolic.svg; do
    install -Dm644 "${icon}" "${pkgdir}/usr/share/${icon}"
  done
}
