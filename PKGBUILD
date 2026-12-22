# Maintainer: Brendan Szymanski <hello@bscubed.dev>

pkgname=hearthsound
pkgver=0.1.7
pkgrel=1
pkgdesc="Self-hostable music server that plays any song on demand"
arch=('x86_64' 'aarch64')
url='https://hearthsound.app'
license=('AGPL-3.0-or-later')
depends=('ffmpeg')
makedepends=('cargo' 'git')
provides=('hearthsound')
conflicts=('hearthsound-bin')
backup=('etc/hearthsound/hearthsound.toml')
options=('!lto')
source=("$pkgname-$pkgver.tar.gz::https://github.com/hearthsound/hearthsound/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('b8198f33ba85306b5aa23b9ae23a82f67c962ce81ce804094d7bd2f034f3cb9e')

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
  install -Dm644 "packaging/hearthsound.toml" "$pkgdir/etc/hearthsound/hearthsound.toml"
}
