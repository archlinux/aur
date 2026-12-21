# Maintainer: Alex Indigo <ai@aegis.one>

pkgname=otk
epoch=1
pkgver=0.1.0beta2
_version=0.1.0-beta.2
pkgrel=1
pkgdesc='Open Terminal Kit, a browser UI for coding-agent backends'
arch=('x86_64' 'aarch64')
url='https://github.com/alexindigo/otk'
license=('LGPL-3.0-only')
depends=('glibc' 'libgcc')
makedepends=('deno')
optdepends=('opencode: coding-agent backend; connect OTK to your running server')
provides=('otk')
conflicts=('otk-bin' 'otk-git')
options=('!strip' '!debug')
source=("otk-${_version}.tar.gz::${url}/archive/refs/tags/v${_version}.tar.gz")
sha256sums=('8415d1139c1761c15c752c8985d49f7dddae3dcb61df2eaa17b7e2fe62d69a96')

build() {
    cd "${srcdir}/otk-${_version}"
    export PATH=/usr/bin:/bin
    export DENO_NO_UPDATE_CHECK=1
    export DENO_DIR="${srcdir}/build-cache"
    deno task compile "${CARCH}-unknown-linux-gnu" "${srcdir}/otk-compiled"
}

package() {
    cd "${srcdir}/otk-${_version}"
    install -Dm755 "${srcdir}/otk-compiled" "${pkgdir}/usr/bin/otk"
    install -Dm644 packaging/systemd/otk.service "${pkgdir}/usr/lib/systemd/user/otk.service"
    install -Dm644 README.md "${pkgdir}/usr/share/doc/otk/README.md"
    install -Dm644 defaults/otk.toml "${pkgdir}/usr/share/doc/otk/otk.toml.example"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 THIRD-PARTY-NOTICES.md "${pkgdir}/usr/share/licenses/${pkgname}/THIRD-PARTY-NOTICES.md"
}
