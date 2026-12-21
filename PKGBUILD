# Maintainer: Christopher Arndt <aur -at- chrisarndt -dot- de>

_pkgname=edisyn
pkgname=$_pkgname-bin
pkgver=38
pkgrel=1
pkgdesc='A cross-platform synthesizer patch editor library'
arch=(i686 x86_64)
url='https://github.com/eclab/edisyn/'
license=(Apache-2.0)
depends=('java-runtime>=21')
provides=($_pkgname)
conflicts=($_pkgname)
source=("$_pkgname-$pkgver.jar::https://people.cs.gmu.edu/~eclab/projects/$_pkgname/$_pkgname.jar"
        "$_pkgname.desktop"
        "$_pkgname.sh")
noextract=("$_pkgname-$pkgver.jar")
sha256sums=('1289c219c96432dda9780cae74cbfcb37b7dcdb84ef77b985c944ccac5b64cb0'
            '6545bfc5fb5e41d1f6917c0c40145f8168c5d205a70ad1fb6810cf57c68fb618'
            '21af7c783d92f63d28a49663b688c4e9b5a6f8797640b2c1f88c8f4e589170b0')

package() {
  install -vDm 644 "$srcdir"/$_pkgname-$pkgver.jar \
    "$pkgdir"/usr/share/java/${_pkgname}/$_pkgname.jar
  install -vDm 755 "$srcdir"/$_pkgname.sh \
    "$pkgdir"/usr/bin/$_pkgname
  install -vDm 644 "$srcdir"/$_pkgname.desktop \
    -t "$pkgdir"/usr/share/applications
}

