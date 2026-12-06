# Maintainer: novica <nnovica@gmail.com>

pkgname=librepaper
pkgver=0.0.90 # renovate: datasource=github-releases depName=LibrePaper/librepaper
pkgrel=1
pkgdesc="A free collaborative writing, editing, and commenting platform"
url="https://github.com/LibrePaper/librepaper"
arch=('x86_64' 'aarch64')
license=('MIT')
depends=(
    glibc
    libgcc
    gtk3
    webkit2gtk-4.1
    libsoup3
    glib2
    cairo
    pango
    harfbuzz
    gdk-pixbuf2
    at-spi2-core
    dbus
    hicolor-icon-theme
)
conflicts=('librepaper-bin')
makedepends=('rust' 'nodejs' 'bun' 'mold')
options=('!lto' '!debug')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/LibrePaper/librepaper/archive/v${pkgver}.tar.gz")

prepare() {
    cd "${srcdir}/${pkgname}-${pkgver}"
    # Pinned wasm renderers, fonts and the CodeMirror binding, verified against their locks
    node tools/assets/pins.mjs fetch
    (cd web && bun install --frozen-lockfile)
    cargo fetch --locked
    cargo fetch --locked --manifest-path desktop/Cargo.toml
}

build() {
  cd "${srcdir}/${pkgname}-${pkgver}"

  export LIBREPAPER_VERSION="v${pkgver}"

  # The CLI embeds the built browser app
  (cd web && bun run build)
  cp README.md web/dist/README.md
  cargo build --release --locked -p librepaper --bin librepaper

  # tauri-build checks that the bundled CLI is in place
  local triple
  triple="$(rustc -vV | sed -n 's/^host: //p')"
  install -Dm755 target/release/librepaper "desktop/binaries/librepaper-${triple}"
  cargo build --release --locked --manifest-path desktop/Cargo.toml --features tauri/custom-protocol
}

package() {
  cd "${srcdir}/${pkgname}-${pkgver}"

  install -Dm755 target/release/librepaper "${pkgdir}/usr/bin/librepaper"
  install -Dm755 desktop/target/release/librepaper-desktop "${pkgdir}/usr/bin/librepaper-desktop"
  install -Dm644 /dev/stdin "${pkgdir}/usr/share/applications/librepaper.desktop" <<EOF
[Desktop Entry]
Categories=Office;
Exec=librepaper-desktop %u
StartupWMClass=librepaper-desktop
Icon=librepaper-desktop
Name=LibrePaper
Terminal=false
Type=Application
MimeType=x-scheme-handler/librepaper
EOF
  install -Dm644 desktop/icons/icon.png "${pkgdir}/usr/share/icons/hicolor/320x320/apps/librepaper-desktop.png"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

sha512sums=('0841500b794f0e3ba9bdc14722551b16e4faddc7776df9f219ee3768b556f9a6d03cab121d79339d1cc3be509450c59410045ea49ccc5e8ae8e9e0d4f1df5d9e')
