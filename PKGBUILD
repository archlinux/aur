# Maintainer: Mikko Tuomikoski <me AT snoozyman DOT eu>

pkgname=mycel
pkgver=0.3.0
pkgrel=1
pkgdesc="A Typst-native workspace for notes and documents"
arch=('x86_64')
url="https://github.com/getmycel/mycel"
license=('AGPL-3.0-or-later')
depends=(
  'cairo'
  'dbus'
  'gdk-pixbuf2'
  'glib2'
  'glibc'
  'gtk3'
  'hicolor-icon-theme'
  'libgcc'
  'libsoup3'
  'wayland'
  'webkit2gtk-4.1'
  'xdg-desktop-portal'
)
makedepends=('bun' 'cargo' 'rust-wasm' 'wasm-bindgen')
optdepends=(
  'xdg-desktop-portal-kde: native file dialogs on KDE Plasma'
  'xdg-desktop-portal-gnome: native file dialogs on GNOME'
  'xdg-desktop-portal-gtk: file dialogs on other desktops'
)
options=('!lto')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('0217349d58a3b961511e3020e48b77a299dbee8670a7486f698b58808119920e')

prepare() {
  cd "${pkgname}-${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc --print host-tuple)"
  cargo fetch --locked --target wasm32-unknown-unknown
  bun install --frozen-lockfile
  # Typst's default fonts (from the cargo registry) and the font store (CTAN).
  bun run fonts
}

build() {
  cd "${pkgname}-${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR="${PWD}/target"
  bun run build:wasm
  bun run --cwd apps/web build
  # custom-protocol embeds the web build instead of pointing at the dev server.
  cargo build --frozen --release -p mycel-app --features tauri/custom-protocol
}

package() {
  cd "${pkgname}-${pkgver}"
  local _tauri=apps/desktop-mobile/src-tauri

  install -Dm755 target/release/mycel-app "${pkgdir}/usr/bin/mycel-app"

  sed -e 's/{{categories}}/Office;/' \
      -e '/{{#if/d' -e '/{{\/if}}/d' \
      -e 's/{{comment}}/A Typst-native workspace for notes and documents/' \
      -e 's/{{exec}}/mycel-app/' \
      -e 's/{{icon}}/mycel-app/' \
      -e 's/{{name}}/Mycel/' \
      -e 's|{{mime_type}}|text/vnd.typst;application/vnd.mycel+zip|' \
      "${_tauri}/linux/mycel.desktop" > mycel.desktop
  install -Dm644 mycel.desktop "${pkgdir}/usr/share/applications/mycel.desktop"
  install -Dm644 "${_tauri}/linux/mycel-mime.xml" \
    "${pkgdir}/usr/share/mime/packages/mycel.xml"
  install -Dm644 "${_tauri}/linux/mycel.thumbnailer" \
    "${pkgdir}/usr/share/thumbnailers/mycel.thumbnailer"

  install -Dm644 "${_tauri}/icons/32x32.png" \
    "${pkgdir}/usr/share/icons/hicolor/32x32/apps/mycel-app.png"
  install -Dm644 "${_tauri}/icons/128x128.png" \
    "${pkgdir}/usr/share/icons/hicolor/128x128/apps/mycel-app.png"
  install -Dm644 "${_tauri}/icons/128x128@2x.png" \
    "${pkgdir}/usr/share/icons/hicolor/256x256/apps/mycel-app.png"

  install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}
