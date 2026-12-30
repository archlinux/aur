# Maintainer: taotieren <admin@taotieren.com>

pkgname=opengnb-git
pkgver=1.6.9
pkgrel=3
pkgdesc="GNB is open source de-centralized VPN to achieve layer3 network via p2p with the ultimate capability of NAT Traversal."
arch=($CARCH)
url="https://github.com/opengnb/opengnb"
license=('GPL-3.0-or-later')
provides=(${pkgname%-git})
conflicts=(${pkgname%-git})
replaces=()
depends=(
    sh
)
makedepends=(git
    sed
    # libnatpmp
    # miniupnpc
    # zlib
)
optdepends=()
backup=()
options=('!makeflags' '!debug' 'emptydirs')
install=${pkgname%-git}.install
source=(
    "${pkgname}::git+${url}.git"
    "${pkgname%-git}.install"
)
sha256sums=('SKIP'
            'f6b68038d619ec96f224e7250fa5624be28a1d4285c2ba6305066bca5f45631e')

pkgver() {
    cd "${srcdir}/${pkgname}"
    git describe --tags --always | sed 's/^v\{0,1\}ver\{0,1\}//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
    git -C "${srcdir}/${pkgname}" clean -dfx

    cd "${srcdir}/${pkgname}"
    #     sed -i -e 's|-I./libs|-I./libs -I/usr/include|g' \
    #         -e 's|-I./libs/miniupnpc/|-I/usr/include/miniupnpc|g' \
    #         -e 's|-I./libs/libnatpmp | |g' \
    #         -e 's|-I./libs/zlib | |g' \
    #         -e 's| -pthread| -pthread -z relro -z now -z shstk|g' Makefile.linux
    sed -i -e 's| -pthread| -pthread -z relro -z now -z shstk|g' Makefile.linux
    sed -i -e 's|sbin|bin|g' scripts/opengnb\@.service
}

build() {
    cd "${srcdir}/${pkgname}"
    make -f Makefile.linux
}

package() {
    cd "${srcdir}/${pkgname}"
    make -f Makefile.linux install

    install -dm0755 "${pkgdir}/etc/opengnb"
    install -Dm0755 bin/* -t "${pkgdir}/usr/bin/"
    install -Dm0644 scripts/${pkgname%-git}@.service -t "${pkgdir}/usr/lib/systemd/system/"
    install -Dm0644 examples/node_config_example/*.conf -t "${pkgdir}/usr/share/${pkgname}/node_config_example/"
    install -Dm0644 examples/node_config_example/scripts/* -t "${pkgdir}/usr/share/${pkgname}/node_config_example/scripts/"
    install -Dm0644 docs/* -t "${pkgdir}/usr/share/doc/${pkgname}/docs/"
    install -Dm0644 README* -t "${pkgdir}/usr/share/doc/${pkgname}/"
    install -Dm0644 LICENSE -t ${pkgdir}/usr/share/licenses/${pkgname}/
}
