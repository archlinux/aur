# Maintainer: Alex Indigo <ai@aegis.one>

pkgname=otk-bin
epoch=1
pkgver=0.1.0beta2
_version=0.1.0-beta.2
pkgrel=1
pkgdesc='Open Terminal Kit, a browser UI for coding-agent backends (release binary)'
arch=('x86_64' 'aarch64')
url='https://github.com/alexindigo/otk'
license=('LGPL-3.0-only')
depends=('glibc' 'libgcc')
optdepends=('opencode: coding-agent backend; connect OTK to your running server')
provides=('otk')
conflicts=('otk' 'otk-git')
options=('!strip' '!debug')
source_x86_64=("${url}/releases/download/v${_version}/otk-${_version}-x86_64-linux.tar.zst")
source_aarch64=("${url}/releases/download/v${_version}/otk-${_version}-aarch64-linux.tar.zst")
sha256sums_x86_64=('30174238733c090e9dc65c9264776cd79c94388f3e0a2b21fb9a4316ebc4fd69')
sha256sums_aarch64=('8a3d9ab94eefa39dd373d4a779949fc84743dd7223bd8c447455484177034dbc')

package() {
    cd "$srcdir"
    install -Dm755 otk "${pkgdir}/usr/bin/otk"
    install -Dm644 otk.service "${pkgdir}/usr/lib/systemd/user/otk.service"
    install -Dm644 README.md "${pkgdir}/usr/share/doc/otk/README.md"
    install -Dm644 otk.toml.example "${pkgdir}/usr/share/doc/otk/otk.toml.example"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 THIRD-PARTY-NOTICES.md "${pkgdir}/usr/share/licenses/${pkgname}/THIRD-PARTY-NOTICES.md"
}
