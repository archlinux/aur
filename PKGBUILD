# Maintainer: Diego Miguel Lozano <hello@diegomiguel.me>

pkgname=mapache-bin
_pkgname=mapache
pkgver=2026.12.30c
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
sha256sums_x86_64=('10a6c72e598e04bcb6b20f8242aab455c4d55ab1c66de89981c4ea9746ef36a2')
sha256sums_aarch64=('b8cb7bb7f46900948feb5ebcce159c0d21ebdd7da6af5b622a5ce38076702331')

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

