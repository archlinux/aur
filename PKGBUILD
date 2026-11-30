# Maintainer: Riccardo Marotti
pkgname=noematon
pkgver=0.1.0
pkgrel=1
pkgdesc='Command-line FM and plucked-string synthesizer with MIDI input and offline WAV rendering'
arch=('x86_64')
url='https://gitlab.com/rutilante/noematon'
license=('MIT OR Apache-2.0')
depends=('alsa-lib' 'glibc' 'libgcc')
makedepends=('cargo' 'pkgconf')
source=("$url/-/archive/v$pkgver/$pkgname-v$pkgver.tar.gz")
sha256sums=('a5f78d27ba3782ef474ed3873a9258c0ef1f59b84a8577dc84fd8650dcf8792e')

prepare() {
  cd "$pkgname-v$pkgver"
  cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
  cd "$pkgname-v$pkgver"
  cargo build --frozen --release
}

check() {
  cd "$pkgname-v$pkgver"
  cargo test --frozen
}

package() {
  cd "$pkgname-v$pkgver"
  install -Dm755 target/release/noematon "$pkgdir/usr/bin/noematon"
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE-MIT LICENSE-APACHE
  install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname" README.md CHANGELOG.md
  install -Dm644 docs/SPEC.md "$pkgdir/usr/share/doc/$pkgname/docs/SPEC.md"
  install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname/examples" examples/*.json
}
