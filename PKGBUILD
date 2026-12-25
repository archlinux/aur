pkgname=zestfiles
pkgver=0.1.2
_tag=v0.1.2
pkgrel=1
pkgdesc="File browser for Wayland desktops"
arch=('x86_64')
url="https://github.com/lemonxah/zestfiles"
license=('MIT' 'ISC')
options=('!lto' '!debug')
depends=(
  'gcc-libs'
  'glibc'
  'hicolor-icon-theme'
  'libglvnd'
  'libxkbcommon'
  'vulkan-icd-loader'
  'wayland'
)
optdepends=(
  '7zip: 7z archives and passwords'
  'avahi: find servers on the local network'
  'curl: save the file of a dropped link'
  'ffmpeg: details of audio and video'
  'ffmpegthumbnailer: thumbnails of videos'
  'fuse3: network folders that gvfs did not mount'
  'git: git status'
  'glib2: network addresses'
  'gvfs: network addresses and phones'
  'gvfs-mtp: Android phones'
  'gvfs-smb: Windows shares'
  'libarchive: archives and ISO files'
  'librsvg: thumbnails of SVG files'
  'plocate: faster searches for names on all disks'
  'polkit: changing files of root and other users'
  'poppler: thumbnails, details and contents of PDF files'
  'udisks2: drives and disk images'
  'unrar: RAR archives'
  'xdg-desktop-portal: show the file dialogs of other programs'
  'xdg-utils: web links when no default web browser is set'
)
makedepends=('cargo')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_tag.tar.gz")
sha256sums=('ca56f168354f1dfdd9eac1a1670c2a2bb11bd64650382e51d682745def3675b3')

prepare() {
  cd "$pkgname-${_tag#v}"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$pkgname-${_tag#v}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

package() {
  cd "$pkgname-${_tag#v}"
  pkg/stage.sh "$pkgdir/usr" target/release
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 assets/symbols/LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE.symbols"
}
