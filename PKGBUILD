# Maintainer: Christian Kugler <syphdias+git@gmail.com>
# Contributor: Moritz Kaspar Rudert (mortzu)
# Contributor: Christian Hesse <mail@eworm.de>

pkgname=blink1
pkgver=2.7.0
_hidapi_ver=0.15.0
pkgrel=1
pkgdesc='software for blink(1) USB RGB LED'
arch=('i686' 'x86_64')
url='https://github.com/todbot/blink1-tool/'
license=('CC-BY-SA-4.0' 'MIT')
depends=('glibc' 'systemd-libs')
makedepends=('git')
conflicts=('blink1-git')
source=("git+https://github.com/todbot/blink1-tool.git#tag=v${pkgver}"
        "git+https://github.com/libusb/hidapi.git#tag=hidapi-${_hidapi_ver}")
sha256sums=('98ee033b7bebe2fecdd548bf9ad7d088a77770b27744f8e1319bae85ca5b4d6c'
            '50c401f3acfc071e65a5e67676ff3f8d19916057e163ae005c1444aa2c5ae35b')

prepare() {
    cd "${srcdir}/${pkgname}-tool"
    git submodule init

    git config submodule.hidapi.url "${srcdir}/hidapi"

    git -c protocol.file.allow=always submodule update
}

build() {
    cd "${srcdir}/${pkgname}-tool"
    # remove no-format, since it conflicts with format-security
    sed -i 's/-Wno-format //' Makefile
    make GIT_TAG="v${pkgver}"
}

package() {
    cd "${srcdir}/${pkgname}-tool"
    # binary
    install -D -m0755 blink1-tool "${pkgdir}/usr/bin/blink1-tool"
    # license
    install -D -m0644 LICENSE.txt "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.txt"
}
