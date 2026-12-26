# Maintainer: Alex Indigo <ai@aegis.one>

pkgname=vostop-bin
pkgver=0.1.0
pkgrel=1
pkgdesc='System monitor and process manager with customizable QML widgets (prebuilt)'
arch=('x86_64')
url='https://github.com/alexindigo/vostop'
license=('GPL-3.0-only')
depends=('glibc' 'libgcc' 'libstdc++' 'qt6-base>=6.12' 'qt6-declarative>=6.12' 'qt6-topqml>=0.3.0')
provides=("vostop=$pkgver")
conflicts=('vostop' 'vostop-git')
options=('!strip' '!debug')
source=("$url/releases/download/v$pkgver/vostop-$pkgver-linux-$CARCH.tar.gz")
sha256sums=('7f9512c650e1e60702b99eb4f464d97ede139f8e69d589a137d92a3c029abf42')

package() {
    cp -a "$srcdir/vostop-$pkgver-linux-$CARCH/usr" "$pkgdir/"
}
