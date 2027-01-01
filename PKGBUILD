# Maintainer: aevre <95831682+aevre@users.noreply.github.com>

pkgname=zaly
pkgver=0.19.0
pkgrel=2
pkgdesc='Terminal coding agent with instant resume and TypeScript plugins'
arch=('x86_64' 'aarch64')
url='https://github.com/folke/zaly'
license=('MIT')
conflicts=('zaly-bin')
depends=('nodejs>=22.18.0' 'bash' 'bubblewrap' 'socat' 'ripgrep' 'glibc' 'gcc-libs')
makedepends=('npm')
optdepends=(
    'git: repository integration'
    'java-runtime: running Java programs with sandbox proxy support'
)
# Preserve prebuilt native modules shipped by npm dependencies.
options=('!strip' '!debug')
source=("${pkgname}-${pkgver}.tgz::https://registry.npmjs.org/@zaly/cli/-/cli-${pkgver}.tgz")
noextract=("${pkgname}-${pkgver}.tgz")
sha256sums=('a4d0f4390d30afe72cbb3bab21e97bd57dbdefd47c97a0cec859585860443544')

build() {
    npm install --global --prefix "${srcdir}/install" \
        --cache "${srcdir}/npm-cache" --ignore-scripts --omit=dev \
        --no-audit --no-fund "${srcdir}/${pkgname}-${pkgver}.tgz"
}

check() {
    "${srcdir}/install/bin/zaly" --version
}

package() {
    install -d "${pkgdir}/usr"
    cp -a --no-preserve=ownership "${srcdir}/install/." "${pkgdir}/usr/"

    install -Dm644 "${pkgdir}/usr/lib/node_modules/@zaly/cli/LICENSE" \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
