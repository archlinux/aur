# Maintainer: Marco Ziliani (rylos)
pkgname=ryfile-git
_pkgname=ryfile
pkgver=0.8.30.r0.g4f0dd74
pkgrel=1
pkgdesc='Fast file manager for the Linux desktop in pure Rust: tabs, dual pane, SMB, SFTP and MTP, archives as folders, eza icons (development version)'
arch=(x86_64 aarch64)
url='https://github.com/rylos/ryfile'
license=('AGPL-3.0-or-later')
depends=(gcc-libs glibc libxkbcommon libglvnd libarchive hicolor-icon-theme shared-mime-info)
makedepends=(cargo git)
optdepends=(
  'wayland: native Wayland window'
  'libx11: X11 window'
  'libxcursor: X11 window'
  'libxrandr: X11 window'
  'libxi: X11 window'
  'udisks2: mount and eject drives from the sidebar'
  'libheif: HEIC/HEIF photos'
  'ffmpegthumbnailer: video thumbnails'
  'mpv: play video and audio in the quick look'
  'poppler: PDF pages in the quick look and their thumbnails'
  'ffmpeg: codecs and bitrate in the info panel'
  'unrar: extract RAR archives'
  '7zip: extract 7z archives and protected ones'
  'libnotify: desktop notifications when long transfers end'
  'fuse3: a local folder for each connection (F4 and opening files on servers)'
)
provides=(ryfile)
conflicts=(ryfile ryfile-bin)
source=("$_pkgname::git+$url.git")
sha256sums=('SKIP')
options=(!lto)

pkgver() {
  cd "$_pkgname"
  printf '%s.r%s.g%s' "$(sed -n 's/^version = "\(.*\)"/\1/p' Cargo.toml | head -1)" \
    "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

prepare() {
  cd "$_pkgname"
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$_pkgname"
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

check() {
  cd "$_pkgname"
  cargo test --frozen --release --jobs 2
}

package() {
  cd "$_pkgname"
  ./packaging/install.sh "$pkgdir" /usr
}
