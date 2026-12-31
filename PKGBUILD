# Maintainer: SHORiN-KiWATA <fcl709@outlook.com>
pkgname=shorin-proton-wrapper-git
pkgver=r158.8b3a811
pkgrel=1
pkgdesc="Simple Proton wrapper for running Windows executables"
arch=('x86_64' 'aarch64')
url="https://github.com/SHORiN-KiWATA/proton-wrapper"
license=('MIT')
depends=('bash' 'python' 'curl' 'gamescope' 'glibc' 'gcc-libs' 'wayland' 'libxkbcommon' 'harfbuzz' 'freetype2' 'fontconfig'
         'hicolor-icon-theme')
optdepends=(
  'steam: Steam runtime support'
  'lutris: Lutris runner support'
  'mangohud: performance overlay for --mangohud'
  'libnotify: desktop notifications during first run'
  'wget: alternative downloader'
  'passt: separate network namespace for game accelerators (--netns)'
  'gcc: Steam overlay for games in the separate network'
  'xdg-desktop-portal: browse for files'
  'python-gobject: type Chinese with fcitx5 in Gamescope'
  'vulkan-driver: draw the windows with the GPU'
  'lib32-cairo: 32-bit programs with PROTON_USE_WOW64=0'
)
makedepends=('git' 'cargo')
options=('!debug')
provides=('shorin-proton-wrapper')
conflicts=('shorin-proton-wrapper')
source=("git+$url.git")
md5sums=('SKIP')

pkgver() {
  cd "$srcdir/proton-wrapper"
  printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

prepare() {
  cd "$srcdir/proton-wrapper"
  cargo fetch --locked --target "$CARCH-unknown-linux-gnu"
}

build() {
  cd "$srcdir/proton-wrapper"
  export CARGO_TARGET_DIR=target SPW_VERSION="$pkgver"
  cargo build --frozen --release
}

check() {
  cd "$srcdir/proton-wrapper"
  export CARGO_TARGET_DIR=target SPW_VERSION="$pkgver"
  cargo test --frozen --release
}

package() {
  cd "$srcdir/proton-wrapper"
  install -Dm755 shorin-proton-wrapper "$pkgdir/usr/bin/shorin-proton-wrapper"
  install -Dm755 target/release/shorin-proton-wrapper-manager "$pkgdir/usr/bin/shorin-proton-wrapper-manager"
  ln -s shorin-proton-wrapper-manager "$pkgdir/usr/bin/shorin-proton-wrapper-configure"
  install -Dm644 shorin-proton-wrapper-run-windows-program.desktop "$pkgdir/usr/share/applications/shorin-proton-wrapper-run-windows-program.desktop"
  install -Dm644 shorin-proton-wrapper-windows-program-configure.desktop "$pkgdir/usr/share/applications/shorin-proton-wrapper-windows-program-configure.desktop"
  install -Dm644 shorin-proton-wrapper-manager.desktop "$pkgdir/usr/share/applications/shorin-proton-wrapper-manager.desktop"
  install -Dm644 -t "$pkgdir/usr/share/applications" io.github.shorin.proton_wrapper_*.desktop
  install -Dm644 icons/shorin-proton.png "$pkgdir/usr/share/icons/hicolor/512x512/apps/shorin-proton.png"
}
