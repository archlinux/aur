# Maintainer: guglovich <guglovich164@gmail.com>
# Created with assistance from DeepSeek V4.1 Flash.

pkgname=smp-server
pkgver=7.2.0
pkgrel=4
pkgdesc="SMP relay server for SimpleX Chat - private messaging without user identifiers"
arch=('x86_64' 'aarch64')
url="https://simplex.chat/docs/server.html"
license=('AGPL-3.0-only')

depends=('glibc' 'openssl')

makedepends=(
    'ghcup-hs-bin'
    'pkg-config'
    'zlib'
    'numactl'
)

optdepends=(
    'caddy: reverse proxy for automated Let'\''s Encrypt TLS certificates'
    'tor: Tor/onion address support and SOCKS proxy for .onion SMP servers'
)

install=smp-server.install

source=(
    "simplexmq-${pkgver}.tar.gz::https://github.com/simplex-chat/simplexmq/archive/refs/tags/v${pkgver}.tar.gz"
    "smp-server.service"
    "smp-server.sysusers"
    "smp-server.tmpfiles"
    "smp-server.ini"
    # git submodules pinned in simplexmq v7.2.0 .gitmodules; the GitHub
    # archive tarball does not include submodule contents
    "libbbs.tar.gz::https://codeload.github.com/simplex-chat/libbbs/tar.gz/5a51a4307e7983d76165e654f34507def5ed409f"
    "blst.tar.gz::https://codeload.github.com/supranational/blst/tar.gz/db3defd0d501cc2bb1cdd59cb955d1a421821441"
    "libsecp256k1.tar.gz::https://codeload.github.com/bitcoin-core/secp256k1/tar.gz/6e2c8bc4ecdc6e71dbe7a368f360d8d453ce435d"
    "libntruprime.tar.gz::https://codeload.github.com/simplex-chat/libntruprime/tar.gz/bf8c0b1015e2c1bde7a35c910e32917ed85cbe1f"
)
sha256sums=(
    '855a3ceea07ecc8f07cc4037ace71f727c1f253307f616cb945deea294b96a4a'
    'c9c3ba27ac46e16d31df5a9c2eb67248729025adcbcbc564c72ab4f5fdec4e7f'
    'd312279b013addc462742f7be042b0a03da6ce92f1bec7feb4e26d6b8cedced5'
    '5bcdba865552a717370c9b809376983ecb6f6cf8e01b9fd45720c403fdc0acb5'
    '5cadf430f8de7fd3eac5bce381c8cd68ba099e1c8e604b0b29fb4b1542c4fecd'
    'dd068067699cddf00fc7a0d707ed180ab667278a5782ed48414e230f52987e46'
    '960c397b801b891e5ca14890c5f9ece050b6c10d5dd6bdcbe8a658e769ac2c8e'
    '3fe9fd705f4fdf2fe90d6e04b6c1fedd7e8f244a119315886f6468f52c2dfc33'
    '00c50098cbbb0d9d8e01a362ce6617834deba4a9a710c1a37136ca8da1b62064'
)

_ghc_ver="9.14.2"
_cabal_ver="3.16.1.0"

_prepare_submodule() {
    # $1: submodule name, $2: directory prefix inside the codeload tarball
    local _tree="simplexmq-${pkgver}"
    rm -rf "${_tree}/cbits/$1"
    mkdir -p "${_tree}/cbits/$1"
    bsdtar -xf "${srcdir}/$1.tar.gz" -C "${_tree}/cbits/$1" --strip-components=1
}

prepare() {
    export PATH="$HOME/.ghcup/bin:$PATH"

    _prepare_submodule libbbs
    _prepare_submodule blst
    _prepare_submodule libsecp256k1
    _prepare_submodule libntruprime

    cabal update
}

build() {
    cd "simplexmq-${pkgver}"

    export PATH="$HOME/.ghcup/bin:$PATH"

    cabal build exe:smp-server
}

package() {
    cd "simplexmq-${pkgver}"

    export PATH="$HOME/.ghcup/bin:$PATH"

    # cabal list-bin output gets contaminated by git submodule log messages,
    # so we find the binary directly in the dist-newstyle build tree
    local _bin
    _bin=$(find dist-newstyle -name "smp-server" -type f -perm /111 | head -1)
    install -Dm755 "${_bin}" "${pkgdir}/usr/bin/smp-server"

    install -Dm644 "${srcdir}/smp-server.service" \
        "${pkgdir}/usr/lib/systemd/system/smp-server.service"

    install -Dm644 "${srcdir}/smp-server.sysusers" \
        "${pkgdir}/usr/lib/sysusers.d/smp-server.conf"

    install -Dm644 "${srcdir}/smp-server.tmpfiles" \
        "${pkgdir}/usr/lib/tmpfiles.d/smp-server.conf"

    # The service is initialized with `smp-server init`, which generates
    # /etc/opt/simplex/smp-server.ini itself. Ship the sample config as
    # documentation instead of dropping a file into /etc.
    install -Dm644 "${srcdir}/smp-server.ini" \
        "${pkgdir}/usr/share/doc/${pkgname}/smp-server.ini.example"
}
