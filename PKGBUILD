# Maintainer: Mahdi Sarikhani <mahdisarikhani@outlook.com>

pkgname=flclash
_name=FlClash
pkgver=0.9.7
_flutter=3.50.3
pkgrel=1
pkgdesc="A multi-platform proxy client based on the Concord core"
arch=('x86_64')
url="https://github.com/concord-net/FlClash"
license=('GPL-3.0-or-later')
depends=('at-spi2-core'
         'cairo'
         'fontconfig'
         'gdk-pixbuf2'
         'glib2'
         'glibc'
         'gtk3'
         'libepoxy'
         'libgcc'
         'libstdc++'
         'libx11'
         'pango'
         'wayland')
makedepends=('chrpath' 'clang' 'cmake' 'fvm' 'gendesk' 'git' 'go' 'ninja' 'rustup')
source=("git+${url}.git#tag=v${pkgver}"
        "git+https://github.com/chen08209/prism_ui.git"
        "git+https://github.com/concord-net/concord.git")
sha256sums=('0d0edcbc70781aaf912202bd72e1947d30338989eb2e98e7d2f762c9ba7c899b'
            'SKIP'
            'SKIP')

prepare() {
    cd "${_name}"
    git submodule init
    git config submodule.plugins/prism_ui.url "${srcdir}/prism_ui"
    git config submodule.concord.url "${srcdir}/concord"
    git -c protocol.file.allow=always submodule update

    sed -i 's|-Werror|-Wno-error|' linux/CMakeLists.txt
    sed -i "s|go1.27.3|$(go version | awk '{ print $3 }')|" concord/crates/tsnet/go/go.mod

    gendesk -f -n \
        --pkgname "${pkgname}" \
        --pkgdesc "${pkgdesc}" \
        --name "${_name}" \
        --categories 'Network' \
        --mimetypes 'x-scheme-handler/clash;x-scheme-handler/clashmeta;x-scheme-handler/flclash' \
        --startupnotify \
        --custom 'Keywords=FlClash;Clash;Concord;Proxy;'

    fvm use "${_flutter}"
    fvm flutter --disable-analytics

}

build() {
    cd "${_name}"
    fvm flutter build linux --release --dart-define APP_ENV=stable
    chrpath --replace "/usr/lib/${pkgname}/lib" build/linux/x64/release/bundle/lib/*plugin.so
}

package() {
    cd "${_name}"
    install -d "${pkgdir}/usr/lib" "${pkgdir}/usr/bin"
    cp -r build/linux/x64/release/bundle "${pkgdir}/usr/lib/${pkgname}"
    ln -s "/usr/lib/${pkgname}/${_name}" "${pkgdir}/usr/bin/${pkgname}"
    install -Dm644 "${pkgname}.desktop" -t "${pkgdir}/usr/share/applications"
    install -Dm644 assets/images/icon.png "${pkgdir}/usr/share/pixmaps/${pkgname}.png"
}
