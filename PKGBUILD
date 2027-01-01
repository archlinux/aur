# Maintainer: Yakov Till <yakov.till@gmail.com>

pkgname=bekenemulator-bin
pkgver=1.0.26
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
sha256sums_x86_64=('7095a4fb9bcf4a3cd7dfd53fe54bb9eef6b1e9681c68516d47ae250631f65cf7')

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
