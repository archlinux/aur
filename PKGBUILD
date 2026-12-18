# Maintainer: Samuel Mesa <samuel.mesa@linuxmail.org>
#
# Hilbert — offline Typst editor (Tauri 2 + Vite/React frontend, Rust backend).
#
# Binary package: repackages the official upstream .deb release verbatim
# (no compilation). The .deb is preferred over the .AppImage because the
# AppImage needs FUSE (fuse2 is no longer in the official Arch repos), while
# the .deb integrates with the system webkit2gtk-4.1/gtk3.
#
# Layout (identical to the official .deb):
#   /usr/bin/hilbert                 — the Tauri binary (UI not embedded)
#   /usr/lib/Hilbert/dist            — the web UI, served at runtime by an
#                                      internal axum server (dist_candidates())
#   /usr/lib/Hilbert/typst-packages  — bundled Typst packages, seeded into cache
#   /usr/lib/Hilbert/gstreamer-1.0   — tauri asset-protocol plugin (inert
#                                      unless the asset protocol is used)

pkgname=hilbert-editor-bin
pkgver=0.2.14
pkgrel=1
pkgdesc="Hilbert: an offline editor for Typst (unofficial), aimed at maths/physics writing"
arch=('x86_64')
url="https://github.com/aburousan/hilbert-editor"
license=('MIT')
# deb Depends: libwebkit2gtk-4.1-0, libgtk-3-0 -> Arch equivalents.
# gcc-libs: libgcc_s.so.1 (Rust runtime). hicolor-icon-theme: ships hicolor icons.
depends=('gcc-libs' 'gtk3' 'hicolor-icon-theme' 'webkit2gtk-4.1')
provides=("${pkgname%-bin}" 'hilbert')
conflicts=("${pkgname%-bin}" 'hilbert')
options=('!strip' '!emptydirs')
install=hilbert-editor-bin.install
source=(
  "https://github.com/aburousan/hilbert-editor/releases/download/tauri-v${pkgver}/Hilbert_${pkgver}_amd64.deb"
  "https://raw.githubusercontent.com/aburousan/hilbert-editor/tauri-v${pkgver}/LICENSE"
)
sha256sums=('73ac3e99a805dc2b5a0ffdbf9bf482a641d6ca0ac33c2935fbd3adb74da45d0f'
            '2cde1fe439d76e921f82f6cabc012ec0d4ae8d3cd270f724f05500a7b1c68bce')

package() {
  cd "$srcdir"

  # Unpack the official .deb (an ar archive; bsdtar reads it natively) and
  # install its payload verbatim: data.tar.gz holds the complete /usr tree
  # (binary, UI, typst packages, icons, .desktop, MIME type).
  install -d deb-extract
  bsdtar -xf "Hilbert_${pkgver}_amd64.deb" -C deb-extract
  bsdtar -xf deb-extract/data.tar.* -C "$pkgdir"

  # The .deb carries no license file; ship the upstream MIT license.
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}