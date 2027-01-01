# Maintainer: Mimogu <https://github.com/Mimogu>
pkgname=nautix
pkgver=0.1.0
pkgrel=1
pkgdesc="Fast, lightweight, keyboard-first native Linux GUI file manager written in Rust"
arch=('x86_64' 'aarch64')
url="https://github.com/Mimogu/nautix"
license=('MIT')
depends=(
  'gcc-libs'
  'glibc'
  'glib2'
  'libglvnd'
  'libxkbcommon'
  'udisks2'
)
makedepends=(
  'cargo'
  'rust'
)
optdepends=(
  'ffmpegthumbnailer: fast video thumbnails'
  'ffmpeg: video thumbnail fallback, duration badges, and media metadata'
  'poppler: PDF thumbnails and multi-page PDF Quick Look'
  'librsvg: SVG thumbnail rendering'
  'ripgrep: accelerated inside-file content search'
  'wl-clipboard: Wayland clipboard integration'
  'xclip: X11 clipboard integration'
  'gvfs: SFTP/SMB/WebDAV/MTP network & phone mounts'
  'xdg-utils: fallback file opener and MIME manager'
  'zip: create .zip archives'
  'unzip: extract and peek .zip archives'
  'zstd: .tar.zst archive compression and extraction'
  '7zip: .7z archive compression, extraction, and peek'
  'git: repository branch pill and file status badges'
)
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('718d1e6eb8e773e8ae7d039c641d7ba5196a6b8e71e74f3e608c14cf0d1e4661')

prepare() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

package() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  install -Dm755 "target/release/${pkgname}" "${pkgdir}/usr/bin/${pkgname}"
  install -Dm644 "assets/${pkgname}.desktop" "${pkgdir}/usr/share/applications/${pkgname}.desktop"
  install -Dm644 "assets/${pkgname}.svg" "${pkgdir}/usr/share/icons/hicolor/scalable/apps/${pkgname}.svg"
}
