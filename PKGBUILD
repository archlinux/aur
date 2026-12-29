# Maintainer: Stokes <jesusmanuelgonzalezmeneses18@gmail.com>

pkgname=educamadrid-correo-bin
_pkgname=educamadrid-correo
pkgver=1.2.0
pkgrel=1
pkgdesc="Buzón: unofficial email client for EducaMadrid (prebuilt binary)"
arch=('x86_64')
url="https://github.com/13Stokes31/educamadrid-correo"
license=('GPL-3.0-only' 'OFL-1.1')
depends=('gtk3' 'libsecret' 'xdg-utils' 'glibc' 'libgcc' 'libstdc++')
optdepends=('org.freedesktop.secrets: remember the session (KWallet or GNOME Keyring)'
            'xdg-desktop-portal: native file dialogs')
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
options=('!strip' '!debug')
source=("$url/releases/download/v$pkgver/buzon-$pkgver-linux-x86_64.tar.gz")
sha256sums=('6b7c7fdfb29d9b448981986929ba8feef32b36ec7b08ea2ba0da3ff1b0f7b16d')

package() {
    cd "buzon-$pkgver-linux-x86_64"
    # The program looks for its data next to itself, also when run through the /usr/bin link.
    install -d "$pkgdir/usr/lib/$_pkgname" "$pkgdir/usr/bin"
    cp -a buzon data lib "$pkgdir/usr/lib/$_pkgname/"
    cp -a share "$pkgdir/usr/"
    ln -s "../lib/$_pkgname/buzon" "$pkgdir/usr/bin/buzon"
    install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
    install -Dm644 "Licencia de la letra.txt" "$pkgdir/usr/share/licenses/$pkgname/OFL.txt"
}
