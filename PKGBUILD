# Maintainer: mel-edo <https://github.com/mel-edo>
pkgname=fpixiv
pkgver=1.0.0
pkgrel=1
pkgdesc="Fast, lightweight desktop Pixiv artwork viewer"
arch=('x86_64')
url="https://github.com/mel-edo/fpixiv"
license=('MIT')
depends=(
  'webkit2gtk-4.1'
  'gtk3'
  'cairo'
  'gdk-pixbuf2'
  'glib2'
  'dbus'
  'hicolor-icon-theme'
)
makedepends=(
  'cargo'
  'nodejs'
  'npm'
  'pkgconf'
  'librsvg'
)
conflicts=('fpixiv-bin')
options=('!lto')
source=(
  "${pkgname}-${pkgver}.tar.gz::https://github.com/mel-edo/fpixiv/archive/refs/tags/v${pkgver}.tar.gz"
  "fpixiv.desktop"
)
sha256sums=(
  '60cbcc7387b5eca8a863e53253f7843ee1336689fec47c65809d8216e5b359d2'
  'e0db71c6b2b0fff14388f483924ddb5be43f920982fa6e3b8cc254dfe7dd1b18'
)

prepare() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  npm ci
  cargo fetch --locked --manifest-path src-tauri/Cargo.toml
}

build() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  export CARGO_TARGET_DIR="${srcdir}/${pkgname}-${pkgver}/src-tauri/target"
  npm run tauri build -- --no-bundle
}

package() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  install -Dm755 "src-tauri/target/release/fpixiv" "${pkgdir}/usr/bin/fpixiv"
  install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "${srcdir}/fpixiv.desktop" "${pkgdir}/usr/share/applications/fpixiv.desktop"
  install -Dm644 "src-tauri/icons/32x32.png" "${pkgdir}/usr/share/icons/hicolor/32x32/apps/fpixiv.png"
  install -Dm644 "src-tauri/icons/128x128.png" "${pkgdir}/usr/share/icons/hicolor/128x128/apps/fpixiv.png"
  install -Dm644 "src-tauri/icons/128x128@2x.png" "${pkgdir}/usr/share/icons/hicolor/256x256@2/apps/fpixiv.png"
  install -Dm644 "src-tauri/icons/icon.png" "${pkgdir}/usr/share/icons/hicolor/512x512/apps/fpixiv.png"
}
