# Maintainer: guglovich <guglovich164@gmail.com>
# Created with assistance from DeepSeek V4.1 Flash.

pkgname=smp-server
pkgver=6.5.0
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
)
sha256sums=(
    'a36cf033a257531f964d47718c432a93ede31b2ad7442dcb4424c449c4e1cfcb'
    'c9c3ba27ac46e16d31df5a9c2eb67248729025adcbcbc564c72ab4f5fdec4e7f'
    'd312279b013addc462742f7be042b0a03da6ce92f1bec7feb4e26d6b8cedced5'
    '5bcdba865552a717370c9b809376983ecb6f6cf8e01b9fd45720c403fdc0acb5'
    '5cadf430f8de7fd3eac5bce381c8cd68ba099e1c8e604b0b29fb4b1542c4fecd'
)

_ghc_ver="9.6.3"
_cabal_ver="3.16.1.0"

prepare() {
    export PATH="$HOME/.ghcup/bin:$PATH"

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
