# Maintainer: Diego Miguel Lozano <hello@diegomiguel.me>

pkgname=mapache-bin
_pkgname=mapache
pkgver=2026.12.17d
pkgrel=1
pkgdesc="A desktop OpenStreetMap editor (prebuilt binary, includes mapache-cli)"
arch=('x86_64' 'aarch64')
url="https://github.com/oxcar/mapache"
license=('GPL-3.0-or-later')
depends=('glibc')
provides=("$_pkgname")
conflicts=("$_pkgname")
options=('!strip' '!debug')

_src="$url/releases/download/v$pkgver"
source=("mapache_logo_round.png")
source_x86_64=("$_pkgname-$pkgver-x86_64.tar.gz::$_src/mapache-linux-x86_64.tar.gz")
source_aarch64=("$_pkgname-$pkgver-aarch64.tar.gz::$_src/mapache-linux-arm64.tar.gz")
sha256sums=('c229b50fe9fa552f13de1bf0bacf64826e123d29d0974de2e1b0453347920974')
sha256sums_x86_64=('1bf91c252bcba0bcdd6be5061fdabd9fef492f1bc4ab5aa2c0c2e33481bc7ea2')
sha256sums_aarch64=('fd40266151739d2e7bb5a5fe79bd50058aa43e99ea6502760bceea53333f07a3')

package() {
  install -Dm755 "$srcdir/mapache"     "$pkgdir/usr/bin/mapache"
  install -Dm755 "$srcdir/mapache-cli" "$pkgdir/usr/bin/mapache-cli"
  install -Dm644 "$srcdir/THIRD-PARTY-LICENSES.txt" \
    "$pkgdir/usr/share/licenses/$pkgname/THIRD-PARTY-LICENSES.txt"
  install -Dm644 "$srcdir/mapache_logo_round.png" \
    "$pkgdir/usr/share/pixmaps/$_pkgname.png"

  install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/$_pkgname.desktop" <<EOF
[Desktop Entry]
Type=Application
Name=Mapache
Comment=A desktop OpenStreetMap editor
Exec=mapache %F
Icon=$_pkgname
Terminal=false
Categories=Education;Geography;Science;
EOF
}

