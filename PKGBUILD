# Maintainer: rad4ngel <rad4ngel@proton.me>
_pluginname=aitum-multistream
_gitname=obs-${_pluginname}
pkgname=obs-${_pluginname}-bin
pkgver=1.1.0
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
b2sums=('bdf0241d5cd80837a899a5e741da7aa5ddcaca1ad40b42cb0d817c809d0b8e2df52498b8cdcda97c013193d1141f01544220cf2c5d941c751728458a69c7b7c8')
sha512sums=('70beb4c3f80b6f0aa44564c5e78df94bb3b67442ff7e76f47759a2c57a8ec919cccb1d9588a702a90fb6b5e6ab908bdf0bd551c5d31d86dff7bbede7f013068c')
sha256sums=('dec4369a8785c170d2326189831ee1e7a6ef5c214555057623925e3536b5587b') // from github

package() {
    bsdtar -xvf data.tar.gz -C "$srcdir/"

    cd ${srcdir}/

    install -Dm755 ./usr/lib/x86_64-linux-gnu/obs-plugins/${_pluginname}.so ${pkgdir}/usr/lib/obs-modules/plugins/${_pluginname}.so
	install -d ${pkgdir}/usr/share/obs/obs-modules/plugins/${_pluginname}/locale/
    cp -r ./usr/share/obs/obs-plugins/${_pluginname}/* "${pkgdir}/usr/share/obs/obs-modules/plugins/${_pluginname}/"

}
