# Maintainer: nasedkinpv <nasedkinpv@users.noreply.github.com>
pkgname=numr-desktop-bin
pkgver=0.11.0
pkgrel=1
pkgdesc="Desktop app for the numr text calculator: variables, units, currencies, live rates"
arch=('x86_64' 'aarch64')
url="https://github.com/nasedkinpv/numr-desktop"
license=('MIT')
depends=('webkit2gtk-4.1' 'gtk3' 'libayatana-appindicator' 'librsvg' 'gcc-libs' 'glibc')
provides=('numr-desktop')
conflicts=('numr-desktop' 'numr-desktop-git')
source=("LICENSE-$pkgver::$url/raw/v$pkgver/LICENSE")
source_x86_64=("$pkgname-$pkgver-amd64.deb::$url/releases/download/v$pkgver/numr_${pkgver}_amd64.deb")
source_aarch64=("$pkgname-$pkgver-arm64.deb::$url/releases/download/v$pkgver/numr_${pkgver}_arm64.deb")
sha256sums=('SKIP')
sha256sums_x86_64=('992147eb2787ac04feca399f429ae15d590afc4593ca9cb27415c16c6b737707')
sha256sums_aarch64=('53b262c93d5db2052fc6586ebc07183b7df5f63f9dcab428eb16f24cc279d145')

package() {
    # makepkg already unpacked the .deb; data.tar.gz holds the file tree.
    bsdtar -xf data.tar.gz -C "$pkgdir"
    find "$pkgdir" -type d -exec chmod 755 {} +
    install -Dm644 "LICENSE-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
