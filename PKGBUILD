# Maintainer: Brendan Szymanski <hello@bscubed.dev>

pkgname=hearthsound-bin
pkgver=0.1.7
pkgrel=1
pkgdesc="Self-hostable music server that plays any song on demand"
arch=('x86_64' 'aarch64')
url='https://hearthsound.app'
license=('AGPL-3.0-or-later')
depends=('ffmpeg')
provides=('hearthsound')
conflicts=('hearthsound')
backup=('etc/hearthsound/hearthsound.toml')
source=(
  "hearthsound.service::https://raw.githubusercontent.com/hearthsound/hearthsound/v$pkgver/packaging/hearthsound.service"
  "hearthsound.sysusers::https://raw.githubusercontent.com/hearthsound/hearthsound/v$pkgver/packaging/hearthsound.sysusers"
  "hearthsound.toml::https://raw.githubusercontent.com/hearthsound/hearthsound/v$pkgver/packaging/hearthsound.toml"
)
source_x86_64=("https://github.com/hearthsound/hearthsound/releases/download/v$pkgver/hearthsound-x86_64-unknown-linux-musl.tar.xz")
source_aarch64=("https://github.com/hearthsound/hearthsound/releases/download/v$pkgver/hearthsound-aarch64-unknown-linux-musl.tar.xz")
sha256sums=('5a1860349d7b1286a60c96697085c490ccde190fa440c34b560eebae24b990b8'
            'e064bd3bfa7eaf7fc5ad7a177e8e31a2679acb2d1e1cf4e10f2fad9b01168fa2'
            '38040c2ccd5a01bccd07e16549a5cf8be87ca54920eca3c1ec3ae66219061c64')
sha256sums_x86_64=('cd2bb793d8c9e65b94dac626db4ca700f3ceb037b0e938a9047e470c2fb2f4ef')
sha256sums_aarch64=('9c947e57cbf4262cfde783955da115422f7e4642d9fab77e5033e6bd96e383bc')

package() {
  install -Dm755 "$srcdir/hearthsound" "$pkgdir/usr/bin/hearthsound"
  install -Dm644 "$srcdir/hearthsound.service" "$pkgdir/usr/lib/systemd/system/hearthsound.service"
  install -Dm644 "$srcdir/hearthsound.sysusers" "$pkgdir/usr/lib/sysusers.d/hearthsound.conf"
  install -Dm644 "$srcdir/hearthsound.toml" "$pkgdir/etc/hearthsound/hearthsound.toml"
}
