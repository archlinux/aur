# Maintainer: Jeremy MountainJohnson <jay@jskier.com>
pkgname=opensgolf
pkgver=0.9.29
pkgrel=1
pkgdesc="Open source engine for Sid Meier's SimGolf (2002), with free art included or your own game files"
arch=('x86_64' 'aarch64')
url='https://github.com/crspytopgn/opensgolf'
license=('GPL-2.0-or-later AND BSD-3-Clause AND OFL-1.1 AND (MIT OR Apache-2.0)')
# libglvnd, libx11, libxi and libxkbcommon are loaded at run time, so namcap does not see them
depends=('alsa-lib' 'glibc' 'hicolor-icon-theme' 'libgcc' 'libglvnd' 'libx11' 'libxi' 'libxkbcommon' 'systemd-libs')
makedepends=('cargo')
optdepends=('xdg-desktop-portal: file picker for your own SimGolf files or CD')
options=('!lto')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('04be03d36c9d4d25cefff4212925675f7baf7eb8e08825dda024ba01485fdc6d')

prepare() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  # the comment before <svg pushes it past where file type detection looks (256 bytes), so desktops took the
  # icon for plain XML and showed a blank: move the comment inside the drawing
  sed -i -e '/^<!--/,/-->$/{H;d}' -e '/^<svg/G' packaging/linux/icons/scalable/*.svg
  cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target
  # upstream's switch for distribution packages: no self-update and no play-time count
  export OPENSGOLF_NO_SELF_UPDATE=1
  cargo build --frozen --release -p opensgolf -p sgtool --features opensgolf/multiplayer
}

check() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable CARGO_TARGET_DIR=target-check
  export OPENSGOLF_NO_SELF_UPDATE=1
  # keeps the tests out of ~/.local/share/opensgolf
  export OPENSGOLF_SAVE_DIR="$srcdir/test-save"
  # the release profile's fat LTO would only make the test programs slow to link
  export CARGO_PROFILE_RELEASE_LTO=off CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16
  # the skipped test expects the play-time count, which OPENSGOLF_NO_SELF_UPDATE leaves out
  cargo test --frozen --release --workspace --features opensgolf/multiplayer -- \
    --skip playcount::tests::the_multiplayer_mode_being_played
}

package() {
  cd "$pkgname-$pkgver"
  local _id=io.github.crspytopgn.OpenSGolf _lib="$pkgdir/usr/lib/$pkgname" _n

  # the game resolves the /usr/bin link and reads packs and lang from beside the real program
  install -Dm755 -t "$_lib" target/release/opensgolf target/release/sgtool
  cp -r --no-preserve=ownership packs lang "$_lib/"
  # as in upstream's packages: the free art is built into the program, the examples are for modders
  rm -rf "$_lib/packs/opensgolf-free/art" "$_lib"/packs/example-*
  install -d "$pkgdir/usr/bin"
  ln -s "../lib/$pkgname/opensgolf" "$pkgdir/usr/bin/opensgolf"

  install -Dm644 -t "$pkgdir/usr/share/applications" "packaging/linux/$_id.desktop"
  install -Dm644 -t "$pkgdir/usr/share/metainfo" "packaging/linux/$_id.metainfo.xml"
  for _n in 64 128 256 512; do
    install -Dm644 -t "$pkgdir/usr/share/icons/hicolor/${_n}x${_n}/apps" "packaging/linux/icons/${_n}x${_n}/$_id.png"
  done
  install -Dm644 -t "$pkgdir/usr/share/icons/hicolor/scalable/apps" "packaging/linux/icons/scalable/$_id.svg"

  install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname" README.md docs/{PLAYING,MODDING,INSTALL}.md
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" \
    crates/sg-core/data/LICENSE-Real-ESRGAN.txt crates/simgolf/fonts/*-OFL.txt vendor/miniquad/LICENSE-MIT
}
