# Maintainer: loupzeur <loup@loupzeur.net>
pkgname=speedifyui
_pkgver=17.4.0-12958
pkgver=${_pkgver/-/.}
pkgrel=0
pkgdesc="Use multiple internet connections in parallel"
arch=('x86_64' 'aarch64' 'armv7h')
url="https://speedify.com/"
license=(unknown)
groups=()
depends=( speedify libayatana-appindicator webkitgtk-6.0)
makedepends=()
provides=()
conflicts=()
replaces=()
backup=()
options=()
install=
source=()
source_x86_64=(http://apt.connectify.me/pool/main/${pkgname:0:1}/${pkgname}/${pkgname}_${_pkgver}_amd64.deb)
source_aarch64=(http://apt.connectify.me/pool/main/${pkgname:0:1}/${pkgname}/${pkgname}_${_pkgver}_arm64.deb)
source_armv7h=(http://apt.connectify.me/pool/main/${pkgname:0:1}/${pkgname}/${pkgname}_${_pkgver}_armhf.deb)
# TODO: i386 is also supported
md5sums_x86_64=('0577dc5dfddbb8250c20aa014a207be2')
sha256sums_x86_64=('d8f6b31d836179f207d7afd50b1aec49f647513e4340772b4abed9c9f075ff34')
sha512sums_x86_64=('04df8a68e3edd5edc76e63c4d347e3c15266e273aec4c3e3c4cea756010289442ccb1d0be41762fefaab32b6bf4e3bd1b8ad5e7661a411556f0fe86bb1098195')
md5sums_aarch64=('SKIP')
md5sums_armv7h=('SKIP')

prepare() {
	cd "$srcdir"
	tar -xf "${srcdir}/data.tar.gz"
}

package() {
	cd "${srcdir}"
	cp -rp usr "${pkgdir}/usr"
}
