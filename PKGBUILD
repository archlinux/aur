# Maintainer: OpenMoka Contributors
pkgname=openmoka
pkgver=1.6.2
pkgrel=1
pkgdesc="Open-source desktop focus cat companion and distraction guard"
arch=('x86_64' 'aarch64')
url="https://github.com/rebizzz/openmoka"
license=('AGPL-3.0-only')
depends=(
  'gtk3'
  'webkit2gtk-4.1'
  'libayatana-appindicator'
  'gtk-layer-shell'
  'alsa-lib'
  'libx11'
  'libxtst'
  'libxi'
  'librsvg'
  'glib-networking'
  'gstreamer'
  'gst-plugins-base-libs'
  'openssl'
)
optdepends=(
  'xdotool: X11 active window tab closing fallback'
  'wtype: Wayland virtual keyboard tab closing'
  'ydotool: compositor-agnostic uinput tab closing'
  'kdotool: KDE Plasma Wayland active window detection'
)
makedepends=('bun' 'cargo' 'rust' 'pkgconf')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/rebizzz/openmoka/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('bcc26bfa90ba223584c1b288b7c2b5ae75adc8bae9ae26ed86506e18b96af21a')

prepare() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  bun install --frozen-lockfile
  cd src-tauri
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  bun run build
  cd src-tauri
  cargo build --release --frozen
}

package() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  install -Dm755 src-tauri/target/release/openmoka "${pkgdir}/usr/bin/openmoka"
  install -Dm644 packaging/openmoka.desktop "${pkgdir}/usr/share/applications/openmoka.desktop"
  install -Dm644 packaging/org.openmoka.app.metainfo.xml "${pkgdir}/usr/share/metainfo/org.openmoka.app.metainfo.xml"
  install -Dm644 src-tauri/icons/openmoka.svg "${pkgdir}/usr/share/icons/hicolor/scalable/apps/openmoka.svg"
  install -Dm644 src-tauri/icons/128x128.png "${pkgdir}/usr/share/icons/hicolor/128x128/apps/openmoka.png"
  install -Dm644 src-tauri/icons/128x128@2x.png "${pkgdir}/usr/share/icons/hicolor/256x256/apps/openmoka.png"
  install -Dm644 src-tauri/icons/icon.png "${pkgdir}/usr/share/icons/hicolor/512x512/apps/openmoka.png"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 NOTICE "${pkgdir}/usr/share/licenses/${pkgname}/NOTICE"
}
