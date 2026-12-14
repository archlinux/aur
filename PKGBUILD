# Maintainer: justbispo <aur.fyxy0@slmail.me>

pkgname=pistol-bin
pkgver=0.6.1
pkgrel=1
pkgdesc='General purpose file previewer'
arch=('x86_64' 'aarch64' 'armv7l')
url='https://github.com/doronbehar/pistol'
license=('MIT')
optdepends=('ranger: file browser to preview files in' 'lf: file browser to preview files in')
conflicts=('pistol' 'pistol-git')
provides=('pistol')
source=(
    "$url/raw/refs/tags/v$pkgver/README.adoc"
    "$url/releases/download/v$pkgver/pistol.1"
)
source_x86_64=("$url/releases/download/v$pkgver/pistol-static-linux-x86_64")
source_aarch64=("$url/releases/download/v$pkgver/pistol-static-linux-aarch64")
source_armv7l=("$url/releases/download/v$pkgver/pistol-static-linux-armv7l")
sha256sums=('397e025e8ecc595d1dcf48307e17f885a747349826bf2c9c8bb5948dbe41713e'
            '83900c0e151dca866785ace057b7dff9e9431db83aa6aca252564775543211e4')
sha256sums_x86_64=('a5cc121a27c0f2a91e9b8dca5cacff644708eead87f23eeee617cbed9c0c032f')
sha256sums_aarch64=('8e8d98d6d4235d7e358f28d485c35a0d3f595169c35ae67cefade83bdf57d409')
sha256sums_armv7l=('7cd20fdc9eb53a025854e9ac64f979fb06de980ff3aefeb3e1185fc2c7e56349')

package() {
    install -Dm755 "pistol-static-linux-$CARCH" "$pkgdir/usr/bin/pistol"
    install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname/" README.adoc
    install -Dm644 -t "$pkgdir/usr/share/man/man1" pistol.1
}
