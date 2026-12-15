pkgname=hyprlab-mote-git
pkgver=1.7.0.r2.g0707c09
pkgrel=1
pkgdesc="GNOME remote desktop client for RDP and VNC (Git version)"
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
makedepends=('cargo' 'gettext' 'git' 'pkgconf' 'rust>=1.94')
optdepends=(
  'libpulse: sound and microphone support'
  'openh264: H.264 video decoding'
  'openssl-3: anonymous TLS for VNC'
  'opus: Opus audio decoding'
  'org.freedesktop.secrets: password storage'
)
provides=("hyprlab-mote=${pkgver}")
conflicts=('hyprlab-mote' 'hyprlab-mote-bin')
options=('!debug' '!lto')
source=('git+https://github.com/hyprlab/mote.git')
sha256sums=('SKIP')

pkgver() {
  cd mote
  git describe --tags --long --abbrev=7 --match 'v[0-9]*' --exclude '*-beta*' |
    sed -E 's/^v//; s/-([0-9]+)-g/.r\1.g/'
}

prepare() {
  cd mote
  cargo fetch --locked --target "${CARCH}-unknown-linux-gnu"
  sed -i 's/^Exec=mote$/Exec=hyprlab-mote/' data/co.hyprlab.Mote.desktop
}

build() {
  cd mote
  cargo build --release --frozen
  tools/build-locale.sh
  msgfmt --desktop --template=data/co.hyprlab.Mote.desktop -d po -o co.hyprlab.Mote.desktop
  msgfmt --xml --template=data/co.hyprlab.Mote.metainfo.xml -d po -o co.hyprlab.Mote.metainfo.xml
}

package() {
  cd mote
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
