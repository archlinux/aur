# shellcheck disable=SC2034,SC2086,SC2128,SC2148,SC2154,SC2164
# Maintainer: Toria <ninetailedtori@uwu.gal>
# Maintainer: Darjan Krijan [https://disc-kuraudo.eu]

url="https://www.amd.com/en/developer/aocc.html"
_major=6-0
pkgver=6.0.0
_sha256sum=''

_fetch_data=$(curl -sA 'Mozilla' "${url}") && {
    _major=$(echo     "${_fetch_data}" | sed -n '/aocc-compiler.*\.tar/s/.*aocc-\([0-9]\+-[0-9]\+\).*/\1/p'                    | head -1)
    pkgver=$(echo     "${_fetch_data}" | sed -n '/aocc-compiler.*\.tar/s/.*aocc-compiler-\([0-9]\+\.[0-9]\+\.[0-9]\+\).*/\1/p' | head -1)
    _sha256sum=$(echo "${_fetch_data}" | sed -n '/aocc-compiler.*\.tar/s/.*| \([a-f0-9]\{64\}\) |.*/\1/p'                      | head -1)
}

DLAGENTS=("https::/usr/bin/curl -A 'Mozilla' -fLC - --retry 3 --retry-delay 3 -o %o %u")
pkgname=aocc
pkgrel=2
pkgdesc="AMD Optimizing C/C++ Compiler"
arch=('x86_64')
license=('custom')
makedepends=('curl' 'sed')
options=('staticlibs' '!strip' 'libtool')
optdepends=('environment-modules')
source=(
    "https://download.amd.com/developer/eula/aocc/aocc-${_major}/aocc-compiler-${pkgver}.tar"
    "modulefile"
)
install=aocc.install
sha256sums=(
    "${_sha256sum}"
    '1740216760f755dc031d54f06c29333bca73f728d89a706f405b41e737bfc56f'
)
# Default compiler flags
# This by default sets your flags to CFLAGS, but you may replace them.
_default_flags="${CFLAGS}"

# path hardcoded in aocc.install. if you change this, change paths there as well
_aocc_prefix=/opt/aocc

package() {
    prefix=${pkgdir}${_aocc_prefix}
    mkdir -p ${prefix}

    cp -rp ${srcdir}/${pkgname}-compiler-${pkgver}/* ${prefix}

    ln -s ${_aocc_prefix}/bin/clang   ${prefix}/bin/aocc-clang
    ln -s ${_aocc_prefix}/bin/clang++ ${prefix}/bin/aocc-clang++
    ln -s ${_aocc_prefix}/bin/flang   ${prefix}/bin/aocc-flang

    # Default flags the compilers should use
    # This only works together with calling the "aocc-" prefixed symlinks above
    # Verbose output should read "Configuration file: /opt/aocc/bin/aocc.cfg"
    echo "${_default_flags}" > ${prefix}/bin/aocc.cfg

    # env-modules (optional)
    cp ${srcdir}/modulefile ${prefix}
    mkdir -p ${pkgdir}/usr/share/modules/modulefiles
    ln -s ${_aocc_prefix}/modulefile ${pkgdir}/usr/share/modules/modulefiles/${pkgname}
}
