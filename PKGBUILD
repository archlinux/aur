# Maintainer: shrippen <mail+r079aujl at arianw dot de>
#
# klang from a release's tag. klangd and Steam Audio's library lie beside the app: it starts
# the service from there, and both find the library by `$ORIGIN`.
pkgname=klang
pkgver=0.2.0
pkgrel=1
pkgdesc="Music player for Navidrome with many ways of listening"
arch=(x86_64)
url="https://github.com/shrippen/klang"
license=(EUPL-1.2)
depends=(alsa-lib breeze-icons dbus gcc-libs glibc hicolor-icon-theme kirigami qt6-base
         qt6-declarative qt6-svg vulkan-icd-loader)
makedepends=(cargo clang cmake curl git pkgconf python qt6-shadertools vulkan-headers)
optdepends=('kwallet: keeps the password (or another Secret Service)'
            'layer-shell-qt: the miniplayer beside the panel on Wayland'
            'libfdk-aac: HE-AAC and AAC with more than two channels'
            'pipewire-alsa: sound beside other programs'
            'libpulse: an equalizer for each output behind the default device')
# makepkg's LTO flags turn the C parts of crates into bitcode that Rust's link cannot read.
options=(!lto !debug)
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('26f67953f2c62bdbc479b35f6c83464206bd7e6f9c32e2db4afb5b5e018ce28e')

prepare() {
  cd "$pkgname-$pkgver"
  cargo fetch --locked --target x86_64-unknown-linux-gnu
}

build() {
  cd "$pkgname-$pkgver"
  export CARGO_TARGET_DIR=target QMAKE=/usr/bin/qmake6
  export RUSTFLAGS="${RUSTFLAGS:-} -C link-arg=-Wl,-rpath,\$ORIGIN"
  # The builder's folders are nobody's business, and differ from build to build.
  RUSTFLAGS+=" --remap-path-prefix=$srcdir=/src --remap-path-prefix=${CARGO_HOME:-$HOME/.cargo}=/cargo"
  cargo build --release --locked -p klang-ui -p klang-daemon
  python3 -I tools/licences.py target/THIRD-PARTY.txt
}

package() {
  cd "$pkgname-$pkgver"
  local phonon
  phonon=$(find target/release/build -path '*audionimbus-sys*/out/lib/libphonon.so' -print -quit)
  scripts/check-phonon.sh "$phonon"
  install -Dm755 -t "$pkgdir/usr/lib/klang" target/release/klang target/release/klangd "$phonon"
  install -d "$pkgdir/usr/bin"
  ln -s ../lib/klang/klang "$pkgdir/usr/bin/klang"

  install -Dm644 -t "$pkgdir/usr/share/applications" packaging/org.shrippen.klang.desktop
  install -Dm644 -t "$pkgdir/usr/share/metainfo" packaging/org.shrippen.klang.metainfo.xml
  install -Dm644 -t "$pkgdir/usr/share/icons/hicolor/scalable/apps" packaging/org.shrippen.klang.svg
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE target/THIRD-PARTY.txt
}
