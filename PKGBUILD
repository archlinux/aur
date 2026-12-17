# Maintainer: Monjaris <ziyanovruzlu750@gmail.com>
pkgname=zdotool
pkgver=0.1.0.r41653f9
pkgrel=1
pkgdesc="Command-line input automation tool using uinput"
arch=('x86_64')
url="https://github.com/Monjaris/zdotool"
license=('AGPL-3.0-only')
depends=('glibc' 'gcc-libs')
makedepends=('xmake' 'git')
options=('!debug')
_commit=41653f95e0db1b8e8f3559b383ab8a2e7cc3eb14
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/${_commit}.tar.gz")
sha256sums=('d310ca2c91736b5b333fc6d4221310d10734e317eda010847d36c01988680d4d')

build() {
    cd "${srcdir}/zdotool-${_commit}"
    xmake f -y -m release
    xmake build -j"$(nproc)" zdotool
}

package() {
    cd "${srcdir}/zdotool-${_commit}"
    install -Dm755 build/linux/x86_64/release/zdotool "${pkgdir}/usr/bin/zdotool"
    install -Dm644 LICENSE.txt "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.txt"

    install -Dm644 packaging/systemd/zdotool-daemon.service \
        "${pkgdir}/usr/lib/systemd/system/zdotool-daemon.service"
    sed -i 's|/usr/local/bin/zdotool|/usr/bin/zdotool|' \
        "${pkgdir}/usr/lib/systemd/system/zdotool-daemon.service"
}
