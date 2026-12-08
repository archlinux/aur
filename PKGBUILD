# Maintainer: rad4ngel <rad4ngel@proton.me>
_pluginname=aitum-multistream
_gitname=obs-${_pluginname}
pkgname=obs-${_pluginname}-bin
pkgver=1.0.10
pkgrel=1
pkgdesc="OBS Studio plugin to multistream by aitum"
arch=('x86_64')
url="https://github.com/Aitum/obs-aitum-multistream"
license=('GPL2')
groups=('obs-aitum-plugins')
depends=('obs-studio>=33.0.0')
provides=("obs-${_pluginname}")
conflicts=("${_gitname}" "obs-plugin-${_pluginname}-git")
source=("${url}/releases/download/${pkgver}/${_pluginname}-linux-gnu.deb")
b2sums=('abaf0c16b533d6bdb68c99c5e2b00b470f367e5f49d9a416a4ebf13742c340773412034117dd097689f582a7bfbb329c1976c65e85beeffb0f088df349a04328')
sha512sums=('39f3fb160992a4dda6a07e1cc1e3bd734c0826625b2a04cf2310230329406d5a40575354432bd30d3b8db1dba921a21295222992c9fa68ea141c65472ace84e4')
sha256sums=('fb9151be4207ae5a5fc8ce3f003688dd56c263a0a79f1b9a91ca332a5d33327b') // from github

package() {
    bsdtar -xvf data.tar.gz -C "$srcdir/"

    cd ${srcdir}/

    install -Dm755 ./usr/lib/x86_64-linux-gnu/obs-plugins/${_pluginname}.so ${pkgdir}/usr/lib/obs-modules/plugins/${_pluginname}.so
	install -d ${pkgdir}/usr/share/obs/obs-modules/plugins/${_pluginname}/locale/
    cp -r ./usr/share/obs/obs-plugins/${_pluginname}/* "${pkgdir}/usr/share/obs/obs-modules/plugins/${_pluginname}/"

}
