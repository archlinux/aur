# Maintainer: Brendan Szymanski <hello@bscubed.dev>

pkgname=hearthsound
pkgver=0.6.0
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
sha256sums=('e6c8b105cbc6c5b6809a42344a9041c634ad68f1a98c64df529a717c7ff99f76')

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
