# Maintainer: Benoit Brummer (Trougnouf) <trougnouf@gmail.com>
pkgname=cfait
pkgver=1.2.3
pkgrel=2
pkgdesc="Powerful, fast and elegant task / TODO manager. (GUI & TUI, CalDAV & local)"
arch=('x86_64' 'aarch64')
url="https://github.com/trougnouf/cfait"
license=('GPL-3.0-or-later')
depends=(
    'libgcc'
    'glibc'
    'fontconfig'        # Required by the GUI for system font discovery
    'libxkbcommon'      # Required by the GUI for keyboard handling (especially on Wayland)
    'vulkan-icd-loader' # Required by the GUI to load Vulkan drivers for rendering
    'org.freedesktop.secrets'  # Required to store the CalDAV password
)
makedepends=('cargo' 'pkgconf' 'git')  # git is needed as long as libdav > 0.10.3 is not released
# Optional dependencies for the GUI and specific features
optdepends=(
    'vulkan-driver: Required by the GUI for hardware-accelerated rendering'
    'wayland: Required by the GUI for Wayland session support'
    'libx11: Required by the GUI for X11 session support'
    'libxcursor: Required by the GUI for X11 cursor support'
    'libxi: Required by the GUI for X11 input devices'
    'libxrandr: Required by the GUI for X11 monitor layout support'
    'xdg-desktop-portal: Required by the GUI for the file picker (export/import)'
)

options=('!lto' '!strip' '!debug')
#source=("cfait-source-v${pkgver}.tar.gz::$url/releases/download/v${pkgver}/cfait-source-v${pkgver}.tar.gz")
source=("https://github.com/trougnouf/cfait/archive/refs/tags/v1.2.3.tar.gz")
sha256sums=('811fb36e6adfc925ef4deae80026f52a0fd59c98fcc0a0d6d5990fc5a3b080f0')
replaces=('rustycal' 'rustache' 'fairouille')
provides=('cfait-tui' 'cfait-gui')

build() {
  cd "$pkgname-$pkgver"
  # Set the target directory to be at the root of the makepkg build area
  export CARGO_TARGET_DIR="$srcdir/target"
  # Skip compiling the problematic fallback RNG.
  # Linux's native getrandom() is used instead.
  export AWS_LC_SYS_NO_JITTER_ENTROPY=1
  export RUST_MIN_STACK=16777216

  # Build both TUI and GUI
  cargo build --release --features gui
}

package() {
  cd "$pkgname-$pkgver"

  install -Dm755 "$srcdir/target/release/cfait" "$pkgdir/usr/bin/cfait"
  install -Dm755 "$srcdir/target/release/cfait-gui" "$pkgdir/usr/bin/cfait-gui"

  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"

  install -Dm644 "assets/cfait.desktop" "$pkgdir/usr/share/applications/cfait.desktop"
  install -Dm644 "assets/cfait.svg" "$pkgdir/usr/share/icons/hicolor/scalable/apps/cfait.svg"
}
