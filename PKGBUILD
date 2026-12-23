# Maintainer: Brendan Szymanski <hello@bscubed.dev>

pkgname=hearthsound
pkgver=0.3.2
pkgrel=1
pkgdesc="Self-hostable music server that plays any song on demand"
arch=('x86_64' 'aarch64')
url='https://hearthsound.app'
license=('AGPL-3.0-or-later')
depends=('ffmpeg' 'ca-certificates')
makedepends=('cargo' 'git')
provides=('hearthsound')
conflicts=('hearthsound-bin')
backup=('etc/hearthsound/hearthsound.toml')
options=('!lto')
source=("$pkgname-$pkgver.tar.gz::https://github.com/hearthsound/hearthsound/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('3c2bee5c91ba79c5e1d77d672701c29e36c2b0ef3f325b2638289ef6a988ee33')

prepare() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export SQLX_OFFLINE=true
  cargo xtask fetch-web-client
  cargo xtask fetch-plugins
  cargo build --frozen --release -p hearthsound
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 "target/release/hearthsound" "$pkgdir/usr/bin/hearthsound"
  install -Dm644 "packaging/hearthsound.service" "$pkgdir/usr/lib/systemd/system/hearthsound.service"
  install -Dm644 "packaging/hearthsound.sysusers" "$pkgdir/usr/lib/sysusers.d/hearthsound.conf"
  install -Dm644 "packaging/hearthsound.tmpfile" "$pkgdir/usr/lib/tmpfiles.d/hearthsound.conf"
  install -Dm644 "packaging/hearthsound.toml" "$pkgdir/etc/hearthsound/hearthsound.toml"
}
