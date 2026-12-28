# Maintainer: MrGilfy <97539132+MrGilfy@users.noreply.github.com>
#
# Luftzug for the AUR: built from the release's source archive on GitHub, against the system's
# WebKitGTK. Its profile is ~/.config/luft and ~/.local/share/luft, separate from the Flatpak's.
# (packaging/arch/ builds the local repository instead.)
#
# The app was called Luft up to 0.3.0, and so was its package: this one takes the place of luft, and
# the folders above keep their name, so games and settings stay where they are.

pkgname=luftzug
pkgver=0.4.0
pkgrel=1
pkgdesc='Play chess and review your games with a local engine'
arch=('x86_64')
url='https://github.com/MrGilfy/luftzug'
license=('GPL-3.0-or-later')
depends=('webkit2gtk-4.1' 'gtk3' 'libsoup3' 'glib2' 'cairo' 'gdk-pixbuf2' 'dbus' 'glibc' 'libgcc' 'hicolor-icon-theme')
makedepends=('cargo' 'nodejs' 'npm')
optdepends=('stockfish: the engine for the analysis (or choose another UCI engine in Settings)')
provides=('luft')
conflicts=('luft')
options=('!lto' '!debug')
source=("$pkgname-$pkgver.tar.gz::https://github.com/MrGilfy/luftzug/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('446d33e8045b156fef404d94dd6859c7a47ff84cb6d2c8ece1d432a0e72f3b59')

prepare() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
  cd app
  npm ci --cache "$srcdir/npm-cache" --no-audit --no-fund
}

build() {
  cd "$pkgname-$pkgver"
  # No path of the build machine in the binary.
  . packaging/release-env.sh
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR="$srcdir/$pkgname-$pkgver/target"
  cd app
  npx --offline tauri build --no-bundle -- --frozen
}

check() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR="$srcdir/$pkgname-$pkgver/target"
  cargo test --release --frozen -p luft-core -q
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 target/release/luftzug "$pkgdir/usr/bin/luftzug"
  install -Dm644 packaging/linux/io.github.mrgilfy.luft.desktop "$pkgdir/usr/share/applications/io.github.mrgilfy.luft.desktop"
  install -Dm644 packaging/linux/io.github.mrgilfy.luft.metainfo.xml "$pkgdir/usr/share/metainfo/io.github.mrgilfy.luft.metainfo.xml"
  install -Dm644 packaging/icons/io.github.mrgilfy.luft.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/io.github.mrgilfy.luft.svg"
  install -Dm644 packaging/icons/io.github.mrgilfy.luft-symbolic.svg "$pkgdir/usr/share/icons/hicolor/symbolic/apps/io.github.mrgilfy.luft-symbolic.svg"
  for size in 16 32 64 128 256 512; do
    install -Dm644 "packaging/icons/hicolor/${size}x${size}/apps/io.github.mrgilfy.luft.png" \
      "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps/io.github.mrgilfy.luft.png"
  done
  install -Dm644 README.md PRIVACY.md CHANGELOG.md -t "$pkgdir/usr/share/doc/$pkgname/"
  install -Dm644 THIRD-PARTY-NOTICES.md THIRD-PARTY-LICENSES.txt -t "$pkgdir/usr/share/licenses/$pkgname/"
}
