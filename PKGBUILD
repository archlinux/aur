# Maintainer: asm0dey <pavel.finkelshtein@gmail.com>

pkgname=vykar-bin
_pkgname=vykar
pkgver=0.31.0
pkgrel=3
pkgdesc='Fast, encrypted, deduplicated backups in Rust — with friendly YAML config, a desktop GUI, and support for S3, custom REST and SFTP storage.'
arch=('x86_64')
url='https://vykar.borgbase.com'
license=('GPL-3.0-or-later')
depends=('glibc' 'libgcc' 'libstdc++' 'gtk3' 'glib2' 'gdk-pixbuf2' 'freetype2' 'fontconfig' 'xdotool')
provides=("$_pkgname")
conflicts=("$_pkgname")
source_x86_64=("$_pkgname-$pkgver-$CARCH-unknown-linux-gnu.tar.gz::https://github.com/borgbase/$_pkgname/releases/download/v$pkgver/$_pkgname-v$pkgver-$CARCH-unknown-linux-gnu.tar.gz"
    "$_pkgname-gui-$pkgver-$CARCH-unknown-linux-gnu.tar.gz::https://github.com/borgbase/$_pkgname/releases/download/v$pkgver/$_pkgname-gui-v$pkgver-$CARCH-unknown-linux-gnu.tar.gz")
sha512sums_x86_64=('8859cb47144374f40d1804d348436566d775a129f34c43b3bfa5feae9df17d9a4b152beb97aa08fb508b6f8d91f8ae45b63d068111dcd34070e522746d3fe93e'
    '214833c0eae74cd442edc1fc2149306bcec238a96ee536c01df8c9e6dedfc14e75d54938ae2bf270e468dc92e103a19bcf3a15a6a3aafe8cebd78251ba6ee04e')

package() {
    install -Dm755 "$srcdir/vykar" "$pkgdir/usr/bin/vykar"
    install -Dm755 "$srcdir/vykar-server" "$pkgdir/usr/bin/vykar-server"
    install -Dm755 "$srcdir/vykar-gui" "$pkgdir/usr/bin/vykar-gui"
}
