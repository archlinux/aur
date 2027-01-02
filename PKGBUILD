# Maintainer: Mimogu <https://github.com/Mimogu>
pkgname=nautix
pkgver=0.1.10
pkgrel=1
pkgdesc="Fast, lightweight, keyboard-first native Linux GUI file manager written in Rust"
arch=('x86_64' 'aarch64')
url="https://github.com/Mimogu/nautix"
license=('MIT')
depends=(
  'gcc-libs'
  'glibc'
  'libglvnd'
  'libxkbcommon'
)
makedepends=(
  'cargo'
  'rust'
)
optdepends=(
  'wayland: native Wayland display backend (not needed on X11-only systems)'
  'libx11: native X11 display backend (not needed on Wayland-only systems)'
  'glib2: gio MIME detection, default apps, and desktop app launching'
  'udisks2: removable drive detection, mount, unmount, and safe eject'
  'xdg-desktop-portal: XDG Desktop Portal OpenFile and Trash integration'
  'ffmpegthumbnailer: fast video thumbnails'
  'ffmpeg: video thumbnail fallback, duration badges, and media metadata'
  'poppler: PDF thumbnails and multi-page PDF Quick Look'
  'librsvg: SVG thumbnail rendering'
  'ripgrep: accelerated inside-file content search'
  'wl-clipboard: Wayland clipboard integration'
  'xclip: X11 clipboard integration'
  'gvfs: FTP/FTPS/SFTP/SMB/WebDAV/MTP network & phone mounts'
  'xdg-utils: fallback file opener and MIME manager'
  'zip: create .zip archives'
  'unzip: extract and peek .zip archives'
  'zstd: .tar.zst archive compression and extraction'
  '7zip: .7z archive compression, extraction, and peek'
  'git: repository branch pill and file status badges'
)
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('d159d1856db7cd46b91e426d4889816d6d2e78d1e5885447c9e729726919d2d1')

prepare() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release --bin nautix
}

package() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  install -Dm755 "target/release/${pkgname}" "${pkgdir}/usr/bin/${pkgname}"
  install -Dm644 "assets/${pkgname}.desktop" "${pkgdir}/usr/share/applications/${pkgname}.desktop"
  install -Dm644 "assets/${pkgname}.svg" "${pkgdir}/usr/share/icons/hicolor/scalable/apps/${pkgname}.svg"
  install -Dm644 "packaging/flatpak/io.github.mimogu.Nautix.metainfo.xml" "${pkgdir}/usr/share/metainfo/io.github.mimogu.Nautix.metainfo.xml"
  install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
