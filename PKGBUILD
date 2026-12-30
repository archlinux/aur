pkgname=openbattlenet
pkgver=0.1.1
_upstream_pkgrel=1
pkgrel=1
pkgdesc="Open source battle.net client for Linux. Not affiliated with Blizzard Ent."
arch=('x86_64')
url="https://github.com/GloriousEggroll/openbnet"
license=('GPL')
makedepends=('unzip')
source=("openbattlenet-$pkgver-x86_64.pkg.tar::$url/releases/download/v$pkgver/openbattlenet-$pkgver-$_upstream_pkgrel-x86_64.pkg.tar.zst")
sha256sums=('d1d690ff69dd2f2118337f45961e8a9999b29397a73c21e3b6d7761022662070')

package() {
    install -dm755 "$pkgdir/usr/bin"
    install -dm755 "$pkgdir/usr/share/libexec/openbnet"
    install -dm755 "$pkgdir/usr/lib/openbattlenet"
    install -dm755 "$pkgdir/usr/share"

    
    cp -r "$srcdir/usr" "$pkgdir"
    install -Dm755 "$srcdir/usr/share/applications/openbattlenet.desktop" "$pkgdir/usr/share/applications"
}
