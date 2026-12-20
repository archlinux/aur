# Maintainer: guglovich <guglovich164@gmail.com>
# Created with assistance from DeepSeek V4.1 Flash.

pkgname=xftp-server
pkgver=6.5.0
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
)
sha256sums=(
    'a36cf033a257531f964d47718c432a93ede31b2ad7442dcb4424c449c4e1cfcb'
    '59dbd4b0623368aa77ad1463160d571010dc37761aea75221626d32db99f519e'
    '2051b0dd85fa6cd7a0feecd9e7206f5dc94ff4ab185330be2c04fd35eb8671de'
    '0076ba293a14e33aae061770b4f71b893bd1dde074cb32d7ee0b704b9d726518'
    '124a49b7604a48ae201618bfc99ceaecbbc4897cf53baadd359e4385b00613a3'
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
