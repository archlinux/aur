# Maintainer: Yakov Till <yakov.till@gmail.com>

pkgname=bekenemulator-bin
pkgver=1.0.23
pkgrel=1
pkgdesc='Beken BK7231/BK7238/BK7252 SoC hardware and CPU emulator (prebuilt binary)'
arch=('x86_64')
url='https://github.com/openshwprojects/BekenEmulator'
license=('GPL-3.0-only')
depends=('glibc' 'libgcc' 'libstdc++')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
# The release binary carries its 19 firmware images appended after the ELF
# section table, so strip's rewrite of the container drops them and the
# packaged binary fails --selftest.
options=('!strip' '!debug')

source_x86_64=("${pkgname}-${pkgver}::${url}/releases/download/v${pkgver}/BekenEmulator-linux-x64")
sha256sums_x86_64=('a1f4fbf2028e99d9c2f9b7c4cc72ff29bb0fda43dbc5b02e71313b39f6b32fd3')

latestver() {
    gh api --paginate repos/openshwprojects/BekenEmulator/releases --jq \
        '.[] | select(.prerelease == false and .draft == false and any(.assets[]; .name == "BekenEmulator-linux-x64")) | .tag_name' |
        sed -nE 's/^v([0-9]+(\.[0-9]+)*)$/\1/p' | sort -V | tail -1
}

check() {
    local _bin="${srcdir}/${pkgname}-${pkgver}"
    # a bare release download arrives non-executable; package() installs the mode it needs
    chmod 755 "${_bin}"
    "${_bin}" --selftest > selftest.log || { cat selftest.log; return 1; }
    tail -n 1 selftest.log
}

package() {
    install -Dm755 "${srcdir}/${pkgname}-${pkgver}" "${pkgdir}/usr/bin/bekensim"
}
