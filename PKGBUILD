# Maintainer: KokaKiwi <kokakiwi+aur@kokakiwi.net>

pkgname=lynvc
pkgver=0.2.0
pkgrel=1
pkgdesc='Real-time male-to-female voice changer'
url='https://codeberg.org/lynx_xdg/LynVC'
license=('GPL-3.0-or-later')
arch=('x86_64' 'aarch64')
# libGL, libxkbcommon, wayland and the X11 libraries are loaded with dlopen
depends=('glibc' 'libgcc' 'hicolor-icon-theme' 'alsa-lib' 'libpipewire' 'jack'
         'libgl' 'libxkbcommon' 'libxkbcommon-x11' 'wayland' 'libx11' 'libxcursor' 'libxi')
makedepends=('cargo' 'clang')
optdepends=('xdg-utils: open the soundboard folder')
options=('!lto')
source=("$pkgname-$pkgver.tar.gz::https://codeberg.org/lynx_xdg/LynVC/archive/v$pkgver.tar.gz"
        'lynvc.desktop')
sha256sums=('9951d9167b99dd80a58f9b474d2017c0233ffa130316c69b00ec77b4fdfa6f7a'
            '92f175a1a2b13f86cff88e4316ac9b30c7d850d811f7925325b4b6cfa4aea6c6')
b2sums=('2c9fd29bbe9d6cb96a3ec22ffd0b9bfbb5d8213251644a6c4f8676822123764d3fec831eb249a2c5d6b069e27da661e97380d849f24789062ba2e16198fe69e2'
        '304a9789eb829a662f8cbb08bc5d5cb8b2583c00c55763fc107ab69477db4b62bbaddb420849bf6d295d8e8ee3331175cc284f0a1b8b3a338c12ec5a42457b23')

export RUSTUP_TOOLCHAIN=${RUSTUP_TOOLCHAIN:-stable}

prepare() {
  cd "$pkgname"

  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$pkgname"

  CARGO_TARGET_DIR=target \
    cargo build --frozen --release
}

check() {
  cd "$pkgname"

  CARGO_TARGET_DIR=target \
    cargo test --frozen --release
}

package() {
  cd "$pkgname"

  install -Dm0755 -t "$pkgdir/usr/bin" target/release/lynvc

  install -Dm0644 -t "$pkgdir/usr/share/applications" "$srcdir/lynvc.desktop"
  install -Dm0644 -t "$pkgdir/usr/share/icons/hicolor/scalable/apps" assets/lynvc.svg

  install -Dm0644 -t "$pkgdir/usr/share/doc/$pkgname" README.md
}
