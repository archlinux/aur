# Maintainer: Marc Jose <marc@hahn-jose.de>
#
# SPDX-FileCopyrightText: 2026 Marc Jose <marc@hahn-jose.de>
# SPDX-License-Identifier: 0BSD
#
# The newest state of main, built from source.

pkgname=kudari-git
pkgver=0.7.1.r2.g08fa8c9
pkgrel=1
pkgdesc='A drop-down terminal for KDE Plasma on Wayland (newest state of main)'
arch=('x86_64')
url='https://github.com/MarcJose/kudari'
# The program contains a copy of alacritty_terminal, which is under Apache-2.0.
license=('MIT AND Apache-2.0')
depends=(
  'glibc' 'libgcc' 'libstdc++' 'hicolor-icon-theme'
  'qt6-base' 'qt6-declarative' 'qt6-svg' 'qt6-wayland' 'layer-shell-qt' 'qqc2-desktop-style'
  'kcolorscheme' 'kconfig' 'kconfigwidgets' 'kcoreaddons' 'kcrash' 'kdeclarative'
  'kglobalaccel' 'ki18n' 'kio' 'kirigami' 'kirigami-addons' 'knotifications' 'knotifyconfig'
  'kstatusnotifieritem' 'kwayland' 'kwidgetsaddons' 'kwindowsystem' 'kxmlgui'
)
makedepends=('git' 'cargo' 'cmake' 'extra-cmake-modules' 'kdoctools' 'kservice' 'clang' 'lld' 'python')
provides=("kudari=$pkgver")
conflicts=('kudari')
# The LTO of makepkg turns the C++ of cxx-qt into GCC bytecode, which the Rust linker
# cannot read. The release profile strips the symbols as it links: debug information would
# only take time to build and leave the package of it empty.
options=('!lto' '!debug')
source=("git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd kudari
  git describe --long --tags --abbrev=7 --match 'v[0-9]*' | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
  cd kudari
  # Not the toolchain that rustup has as its default, which may be nightly.
  export RUSTUP_TOOLCHAIN=stable
  # rustup updates it only when asked to; cargo would stop later, without saying what to do.
  local needed found
  needed=$(sed -n 's/^rust-version = "\(.*\)"/\1/p' Cargo.toml)
  found=$(rustc --version | cut -d' ' -f2)
  if (($(vercmp "$found" "$needed") < 0)); then
    echo "Kudari needs Rust $needed or newer, but this is $found. Update it, with rustup by: rustup update stable" >&2
    return 1
  fi
  cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
  export RUSTUP_TOOLCHAIN=stable CARGO_NET_OFFLINE=true
  cmake -S kudari -B build -DCMAKE_INSTALL_PREFIX=/usr
  cmake --build build
}

check() {
  cd kudari
  export RUSTUP_TOOLCHAIN=stable CARGO_NET_OFFLINE=true CARGO_TARGET_DIR="$srcdir/build/cargo"
  cargo test --frozen --package kudari-core
}

package() {
  DESTDIR="$pkgdir" cmake --install build
  # Files of their own, as pacman can be set to leave out /usr/share/doc.
  install -Dm644 kudari/LICENSES/MIT.txt "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 kudari/THIRD_PARTY_LICENSES -t "$pkgdir/usr/share/licenses/$pkgname"
}
