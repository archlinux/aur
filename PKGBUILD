# Maintainer: SHORiN-KiWATA <fcl709@outlook.com>
pkgname=jieqiao-git
pkgver=1.3.0.r165.gd8cf8fe
pkgrel=1
pkgdesc="Simple Proton wrapper for running Windows executables"
arch=('x86_64' 'aarch64')
url="https://github.com/Shorin-Linux/jieqiao"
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
provides=('jieqiao' 'shorin-proton-wrapper')
conflicts=('jieqiao' 'shorin-proton-wrapper')
replaces=('shorin-proton-wrapper' 'shorin-proton-wrapper-git')
source=("git+$url.git")
md5sums=('SKIP')

pkgver() {
  cd "$srcdir/jieqiao"
  printf '%s.r%s.g%s' "$(sed -n 's/^version = "\(.*\)"$/\1/p' Cargo.toml)" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

prepare() {
  cd "$srcdir/jieqiao"
  cargo fetch --locked --target "$CARCH-unknown-linux-gnu"
}

build() {
  cd "$srcdir/jieqiao"
  export CARGO_TARGET_DIR=target JIEQIAO_VERSION="$pkgver"
  cargo build --frozen --release
}

package() {
  cd "$srcdir/jieqiao"
  install -Dm755 -t "$pkgdir/usr/bin" jieqiao target/release/jieqiao-manager
  ln -s jieqiao-manager "$pkgdir/usr/bin/jieqiao-configure"
  install -Dm644 -t "$pkgdir/usr/share/applications" *.desktop
  install -Dm644 -t "$pkgdir/usr/share/icons/hicolor/512x512/apps" icons/jieqiao.png

  # What scripts, other launchers and exported entries call it by from before.
  ln -s jieqiao "$pkgdir/usr/bin/shorin-proton-wrapper"
  ln -s jieqiao-manager "$pkgdir/usr/bin/shorin-proton-wrapper-manager"
  ln -s jieqiao-manager "$pkgdir/usr/bin/shorin-proton-wrapper-configure"
  ln -s jieqiao.png "$pkgdir/usr/share/icons/hicolor/512x512/apps/shorin-proton.png"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
