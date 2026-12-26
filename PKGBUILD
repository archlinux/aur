# Maintainer: guglovich <guglovich164@gmail.com>
# Created with assistance from DeepSeek V4.1 Flash.

pkgname=xftp-server
pkgver=7.2.0
pkgrel=5
pkgdesc="XFTP relay server for SimpleX Chat - private file transfer without metadata"
arch=('x86_64' 'aarch64')
url="https://simplex.chat/docs/xftp-server.html"
license=('AGPL-3.0-only')

depends=('glibc' 'openssl')

makedepends=(
    'ghcup-hs-bin'
    'pkg-config'
    'zlib'
    'numactl'
)

optdepends=(
    'tor: Tor/onion address support'
)

keywords=('simplex' 'simplex-chat' 'simplex-server' 'xftp' 'file-transfer' 'privacy')

options=('!debug')

install=xftp-server.install

source=(
    "simplexmq-${pkgver}.tar.gz::https://github.com/simplex-chat/simplexmq/archive/refs/tags/v${pkgver}.tar.gz"
    "xftp-server.service"
    "xftp-server.sysusers"
    "xftp-server.tmpfiles"
    "xftp-server.ini"
    # git submodules pinned in simplexmq v7.2.0 .gitmodules; the GitHub
    # archive tarball does not include submodule contents
    "libbbs.tar.gz::https://codeload.github.com/simplex-chat/libbbs/tar.gz/5a51a4307e7983d76165e654f34507def5ed409f"
    "blst.tar.gz::https://codeload.github.com/supranational/blst/tar.gz/db3defd0d501cc2bb1cdd59cb955d1a421821441"
    "libsecp256k1.tar.gz::https://codeload.github.com/bitcoin-core/secp256k1/tar.gz/6e2c8bc4ecdc6e71dbe7a368f360d8d453ce435d"
    "libntruprime.tar.gz::https://codeload.github.com/simplex-chat/libntruprime/tar.gz/bf8c0b1015e2c1bde7a35c910e32917ed85cbe1f"
)
sha256sums=(
    '855a3ceea07ecc8f07cc4037ace71f727c1f253307f616cb945deea294b96a4a'
    '59dbd4b0623368aa77ad1463160d571010dc37761aea75221626d32db99f519e'
    '2051b0dd85fa6cd7a0feecd9e7206f5dc94ff4ab185330be2c04fd35eb8671de'
    '0076ba293a14e33aae061770b4f71b893bd1dde074cb32d7ee0b704b9d726518'
    '124a49b7604a48ae201618bfc99ceaecbbc4897cf53baadd359e4385b00613a3'
    'dd068067699cddf00fc7a0d707ed180ab667278a5782ed48414e230f52987e46'
    '960c397b801b891e5ca14890c5f9ece050b6c10d5dd6bdcbe8a658e769ac2c8e'
    '3fe9fd705f4fdf2fe90d6e04b6c1fedd7e8f244a119315886f6468f52c2dfc33'
    '00c50098cbbb0d9d8e01a362ce6617834deba4a9a710c1a37136ca8da1b62064'
)

_ghc_ver="9.14.2"
_cabal_ver="3.16.1.0"

_prepare_submodule() {
    # $1: submodule name; strip the codeload tarball's top dir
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

    cabal build exe:xftp-server
}

package() {
    cd "simplexmq-${pkgver}"

    export PATH="$HOME/.ghcup/bin:$PATH"

    local _bin
    _bin=$(find dist-newstyle -name "xftp-server" -type f -perm /111 | head -1)
    install -Dm755 "${_bin}" "${pkgdir}/usr/bin/xftp-server"

    install -Dm644 "${srcdir}/xftp-server.service" \
        "${pkgdir}/usr/lib/systemd/system/xftp-server.service"

    install -Dm644 "${srcdir}/xftp-server.sysusers" \
        "${pkgdir}/usr/lib/sysusers.d/xftp-server.conf"

    install -Dm644 "${srcdir}/xftp-server.tmpfiles" \
        "${pkgdir}/usr/lib/tmpfiles.d/xftp-server.conf"

    # The service is initialized with `xftp-server init`, which generates
    # /etc/opt/simplex-xftp/file-server.ini itself. Ship the sample config as
    # documentation instead of dropping a file into /etc.
    install -Dm644 "${srcdir}/xftp-server.ini" \
        "${pkgdir}/usr/share/doc/${pkgname}/file-server.ini.example"
}
