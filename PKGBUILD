# Maintainer: Brendan Szymanski <hello@bscubed.dev>

pkgname=hearthsound-bin
pkgver=0.6.1
pkgrel=1
pkgdesc="Self-hostable music server that plays any song on demand"
arch=('x86_64' 'aarch64')
url='https://hearthsound.app'
license=('AGPL-3.0-or-later')
depends=('ffmpeg' 'ca-certificates')
provides=('hearthsound')
conflicts=('hearthsound')
backup=('etc/hearthsound/hearthsound.toml')
source=(
  "hearthsound.service::https://raw.githubusercontent.com/hearthsound/hearthsound/v$pkgver/packaging/hearthsound.service"
  "hearthsound.sysusers::https://raw.githubusercontent.com/hearthsound/hearthsound/v$pkgver/packaging/hearthsound.sysusers"
  "hearthsound.tmpfile::https://raw.githubusercontent.com/hearthsound/hearthsound/v$pkgver/packaging/hearthsound.tmpfile"
  "hearthsound.toml::https://raw.githubusercontent.com/hearthsound/hearthsound/v$pkgver/packaging/hearthsound.toml"
)
source_x86_64=("https://github.com/hearthsound/hearthsound/releases/download/v$pkgver/hearthsound-x86_64-unknown-linux-musl.tar.xz")
source_aarch64=("https://github.com/hearthsound/hearthsound/releases/download/v$pkgver/hearthsound-aarch64-unknown-linux-musl.tar.xz")
sha256sums=('5a1860349d7b1286a60c96697085c490ccde190fa440c34b560eebae24b990b8'
            'e064bd3bfa7eaf7fc5ad7a177e8e31a2679acb2d1e1cf4e10f2fad9b01168fa2'
            'dee146530fa6620d565511aa93c18a5c9121ae52d6afd71d7afeb86de07b21f0'
            '38040c2ccd5a01bccd07e16549a5cf8be87ca54920eca3c1ec3ae66219061c64')
sha256sums_x86_64=('1bf235e374fbd67149983bc7ebe246909befaccc53e55524cd84d487faf2a660')
sha256sums_aarch64=('f600aae2f9098d6a4fb080dbca261dd544b77e4f835684d38adb19a7b582fff4')

package() {
  install -Dm755 "$srcdir/hearthsound-$CARCH-unknown-linux-musl/hearthsound" "$pkgdir/usr/bin/hearthsound"
  install -Dm644 "$srcdir/hearthsound.service" "$pkgdir/usr/lib/systemd/system/hearthsound.service"
  install -Dm644 "$srcdir/hearthsound.sysusers" "$pkgdir/usr/lib/sysusers.d/hearthsound.conf"
  install -Dm644 "$srcdir/hearthsound.tmpfile" "$pkgdir/usr/lib/tmpfiles.d/hearthsound.conf"
  install -Dm644 "$srcdir/hearthsound.toml" "$pkgdir/etc/hearthsound/hearthsound.toml"
}
