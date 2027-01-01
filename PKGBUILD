# Maintainer: Valentin Lukyanets <valikluks95@gmail.com>
pkgname=sppy-server
pkgver=0.10.0
pkgrel=2
pkgdesc="Server for sppy, synchronized video watching with friends (headless room server)"
arch=('x86_64')
url="https://github.com/vlukyanets/sppy"
license=('MIT OR Apache-2.0')
depends=('gcc-libs' 'glibc')
makedepends=('cargo')
options=('!lto' '!debug')
source=("sppy-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('8afdfe8cfab1248d36464716c633ce9d8c2284f2df4fb04471da96ae44b17902')

prepare() {
  cd "sppy-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "sppy-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  export RUSTFLAGS="$RUSTFLAGS --remap-path-prefix=$srcdir=/"
  cargo build --frozen --profile dist -p sppy-server-cli
}

package() {
  cd "sppy-$pkgver"
  install -Dm755 target/dist/sppy-server -t "$pkgdir/usr/bin/"
  # Run at boot as user sppy: systemctl enable --now sppy-server (README: As a service).
  install -Dm644 contrib/systemd/sppy-server.service -t "$pkgdir/usr/lib/systemd/system/"
  install -Dm644 contrib/systemd/sppy-server.sysusers "$pkgdir/usr/lib/sysusers.d/sppy-server.conf"
  install -Dm644 README.md examples/server.toml.example -t "$pkgdir/usr/share/doc/$pkgname/"
  install -Dm644 LICENSE-MIT LICENSE-APACHE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
