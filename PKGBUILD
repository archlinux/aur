# Maintainer: Vitaliy VVS Star <vitaliy <dot> star <at> Gmail-DOT-Com

pkgname=mermaidjs-desktop-client-git
pkgver=4.2.0.r37.g3263a92
pkgrel=1
pkgdesc='Desktop editor for Mermaid diagrams with real-time preview, syntax highlighting, and SVG/PNG export'
arch=('x86_64')
url='https://github.com/skydiver/mermaidjs-desktop-client'
license=('MIT')
depends=('gtk3' 'webkit2gtk-4.1' 'hicolor-icon-theme')
makedepends=('git' 'rust' 'nodejs' 'pnpm')
provides=("${pkgname%-git}")
conflicts=("${pkgname%-git}")
# rust-lld cannot link GCC LTO objects produced by aws-lc-sys when makepkg injects -flto into CFLAGS
options=('!lto')
source=("git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "${srcdir}/${pkgname%-git}"
  local ver=$(sed -n 's/^version = "\(.*\)"/\1/p' src-tauri/Cargo.toml | head -n1)
  printf '%s.r%s.g%s' "$ver" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

build() {
  cd "${srcdir}/${pkgname%-git}"

  pnpm install --frozen-lockfile
  pnpm build

  cd src-tauri
  cargo fetch --locked --target "$CARCH-unknown-linux-gnu"
  # Without tauri/custom-protocol the binary is a dev build that tries to
  # load the frontend from devUrl (http://localhost:1420) instead of the
  # embedded dist/ assets; upstream relies on `tauri build` enabling it.
  cargo build --frozen --release --features tauri/custom-protocol
}

package() {
  cd "${srcdir}/${pkgname%-git}"

  install -Dm755 src-tauri/target/release/mermaidjs_desktop_client \
    "${pkgdir}/usr/bin/mermaid-desktop"

  install -Dm644 src-tauri/icons/32x32.png \
    "${pkgdir}/usr/share/icons/hicolor/32x32/apps/mermaid-desktop.png"
  install -Dm644 src-tauri/icons/128x128.png \
    "${pkgdir}/usr/share/icons/hicolor/128x128/apps/mermaid-desktop.png"
  install -Dm644 "src-tauri/icons/128x128@2x.png" \
    "${pkgdir}/usr/share/icons/hicolor/256x256/apps/mermaid-desktop.png"
  install -Dm644 src-tauri/icons/icon.png \
    "${pkgdir}/usr/share/icons/hicolor/512x512/apps/mermaid-desktop.png"

  # Mirrors upstream src-tauri/linux/desktop-entry.template
  install -Dm644 /dev/stdin "${pkgdir}/usr/share/applications/mermaid-desktop.desktop" <<EOF
[Desktop Entry]
Type=Application
Name=Mermaid Desktop
Comment=${pkgdesc}
Exec=mermaid-desktop %f
Icon=mermaid-desktop
Terminal=false
Categories=Graphics;2DGraphics;VectorGraphics;
MimeType=text/vnd.mermaid;text/plain;
StartupWMClass=mermaid-desktop
EOF

  install -Dm644 src-tauri/linux/mermaid-desktop.xml \
    "${pkgdir}/usr/share/mime/packages/mermaid-desktop.xml"
}
