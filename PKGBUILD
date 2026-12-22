# Maintainer: pokemonpasta
_pkgname=open-wallpaper-engine
pkgname=$_pkgname-bin
pkgdesc="Open source scene renderer, mostly for linux."
pkgver=0.4.3
pkgrel=1

arch=(x86_64 aarch64)
url="https://github.com/waywallen/open-wallpaper-engine"
license=("GPL-2.0-only")
depends=(waywallen-bin)
conflicts=(open-wallpaper-engine)

options=(!strip !debug)

source=("$pkgname-$pkgver.zip::https://github.com/waywallen/open-wallpaper-engine/releases/download/v$pkgver/open-wallpaper-engine-$pkgver-linux-$CARCH.zip")
noextract=("$pkgname-$pkgver.zip")
sha256sums=('ff6e85cca59acd1780b4e1bfeccd945e25f7ea4488f8518fb6201c89cd1a4ec9')

_pluginpath="opt/waywallen-bin/usr/share/waywallen/plugins/org.waywallen.$_pkgname"

package() {
	install -dm755 "$pkgdir/$_pluginpath"
	
	bsdtar -xf "$srcdir/$pkgname-$pkgver.zip" -C "$pkgdir/$_pluginpath" --no-same-owner
	
	chmod -R u=rwX,go=rX "$pkgdir/$_pluginpath"
}
