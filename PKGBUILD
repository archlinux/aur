# Maintainer: Diego Miguel Lozano <hello@diegomiguel.me>

pkgname=mapache-bin
_pkgname=mapache
pkgver=2026.12.26a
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
sha256sums_x86_64=('c7c02ffab4c9cf3e6f72e773e952e6036d32de96d5efc984de897d1f6c075bd4')
sha256sums_aarch64=('5675964678d98ae858bbb4ccd40a27a532d9aff13461f460ab8ae7984f940b56')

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

