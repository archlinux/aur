# Maintainer: Francesco Magazzu <2010800+postadelmaga@users.noreply.github.com>

pkgname=nothingctl
pkgver=0.2.0
pkgrel=2
pkgdesc="Control Nothing and CMF audio devices over Bluetooth"
arch=('x86_64')
url="https://github.com/FormalSnake/nothingctl"
license=('MIT')
depends=('bluez' 'dbus' 'gcc-libs' 'glibc')
makedepends=('cargo' 'git' 'pkgconf')
source=("git+$url.git#tag=v$pkgver"
        'fast-pair-and-spatial.patch')
sha256sums=('354822bb00707187362e18562c8863b268e084dcf3fd0f6c16cb941ef82e57a2'
            'a74a074529708532c9eab29e891298c507fc81fbe596cd161788d24b22ee9d1b')

prepare() {
  cd "$pkgname"
  # https://github.com/FormalSnake/nothingctl/pull/1, drop once released
  patch -Np1 -i "$srcdir/fast-pair-and-spatial.patch"
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/^host: //p')"
}

build() {
  cd "$pkgname"
  export CARGO_TARGET_DIR=target
  cargo build --release --frozen
}

check() {
  cd "$pkgname"
  export CARGO_TARGET_DIR=target
  cargo test --release --frozen
}

package() {
  cd "$pkgname"
  install -Dm755 "target/release/$pkgname" -t "$pkgdir/usr/bin/"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
  install -Dm644 README.md docs/protocol.md -t "$pkgdir/usr/share/doc/$pkgname/"
}
