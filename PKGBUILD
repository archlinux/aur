# Maintainer: André Kugland <kugland@gmail.com>

_pkgname=neocities-deploy
pkgname=$_pkgname-bin
pkgdesc='Command-line tool for deploying your Neocities site (prebuilt statically-linked binary)'
url="https://github.com/kugland/$_pkgname"
pkgver=0.2.0
pkgrel=1
arch=('x86_64' 'i686' 'aarch64' 'armv7h')
license=('GPL-3.0-or-later')
provides=("$_pkgname")
conflicts=("$_pkgname")
options=(!debug)
source=("$_pkgname-$pkgver.tar.gz::${url}/archive/refs/tags/v$pkgver.tar.gz") # For README.md
source_x86_64=("$_pkgname-$pkgver-bin-x86_64.tar.gz::${url}/releases/download/v$pkgver/$_pkgname-Linux-x86_64-musl.tar.gz")
source_i686=("$_pkgname-$pkgver-bin-i686.tar.gz::${url}/releases/download/v$pkgver/$_pkgname-Linux-i686-musl.tar.gz")
source_aarch64=("$_pkgname-$pkgver-bin-aarch64.tar.gz::${url}/releases/download/v$pkgver/$_pkgname-Linux-aarch64-musl.tar.gz")
source_armv7h=("$_pkgname-$pkgver-bin-arm.tar.gz::${url}/releases/download/v$pkgver/$_pkgname-Linux-arm-musl.tar.gz")
sha256sums=('dc16033ac2e434db59de06ce3dda765b26a3daa38fa2384731dba36168c3619b')
sha256sums_x86_64=('73ea76ccebb9138483ca1c0a98afc3660c93d0515adaad342e8235eda75637f9')
sha256sums_i686=('ccb4b1a7dd60611610d9f179d267cfd0f83060b8cf9c86aaab466d607988028f')
sha256sums_aarch64=('e8ca6be9e91ef3176aa2a60d1b544c681180b10f2c19352011b410c13006bc3d')
sha256sums_armv7h=('e19d0074c7dae1c77009751c9f64629161031dccf13231998a065981ac107306')

package() {
    cd "$srcdir"
    install -Dm0755 -t "$pkgdir/usr/bin/" neocities-deploy
    cd "$srcdir/$_pkgname-$pkgver"
    install -Dm0644 -t "$pkgdir/usr/share/doc/$_pkgname/" README.md
}
