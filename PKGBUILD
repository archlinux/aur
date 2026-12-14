# Maintainer: Christian Kühn (damachin3 at proton dot me)
_pkgbase=coolerdash
pkgname=${_pkgbase}-git
pkgver=4.0.0.r0.g9357eab
pkgrel=1
provides=('coolerdash')
replaces=('coolerdash')
conflicts=('coolerdash')
pkgdesc="Plug-in for CoolerControl that extends the LCD functionality with additional features"
arch=('x86_64')
url="https://github.com/damachine/coolerdash"
license=('MIT')
depends=('cairo' 'coolercontrold' 'curl' 'fontconfig' 'gdk-pixbuf2' 'glibc' 'hidapi' 'jansson' 'libusb' 'ttf-roboto')
makedepends=('git')
backup=('var/lib/coolercontrol/plugins/coolerdash/config.json')
install=coolerdash.install
_commit=9357eabc0d7cbe936f260ad471b2d07de63a52ca
source=("${_pkgbase}::git+https://github.com/damachine/${_pkgbase}.git#commit=${_commit}")
sha256sums=('SKIP') # SKIP for git repo source builds

pkgver() {
    cd "${srcdir}/${_pkgbase}"
    git describe --tags --long --match "v*" | sed -E 's/^v//; s/-([0-9]+)-g/\.r\1.g/; s/-/./g'
}

build() {
    cd "${srcdir}/${_pkgbase}"
    make clean
    make
}

package() {
    cd "${srcdir}/${_pkgbase}"
    make install REALOS=no DESTDIR="${pkgdir}" PLUGIN_VERSION="${pkgver}" \
        licensedir="/usr/share/licenses/${pkgname}"
    chmod 711 "${pkgdir}/var/lib/coolercontrol"
}
