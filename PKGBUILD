# Maintainer: aevre <immort521+aur@gmail.com>

pkgname=zaly
pkgver=0.16.0
pkgrel=1
_npmver=11.21.3
pkgdesc='Terminal coding agent with instant resume and TypeScript plugins'
arch=('x86_64' 'aarch64')
url='https://github.com/folke/zaly'
license=('MIT')
conflicts=('zaly-bin')
depends=('nodejs>=22.18.0' 'bash' 'bubblewrap' 'socat' 'ripgrep' 'glibc' 'gcc-libs')
optdepends=(
    'git: repository integration'
    'java-runtime: running Java programs with sandbox proxy support'
)
# Preserve prebuilt native modules shipped by npm dependencies.
options=('!strip' '!debug')
# Use a local npm toolchain to avoid installing system npm and its dependencies.
source=(
    "${pkgname}-${pkgver}.tgz::https://registry.npmjs.org/@zaly/cli/-/cli-${pkgver}.tgz"
    "npm-${_npmver}.tgz::https://registry.npmjs.org/npm/-/npm-${_npmver}.tgz"
)
noextract=("${pkgname}-${pkgver}.tgz")
sha256sums=('995618cee345716a7652f96db65a1965480c11bbde9c71dcc76d9f7fb2f69f9c'
            'ee5fc68e724c4bdba38db9d96d9c661d4e736e4be7001ae44d2fbbaa52159514')

build() {
    node "${srcdir}/package/bin/npm-cli.js" install --global --prefix "${srcdir}/install" \
        --cache "${srcdir}/npm-cache" --ignore-scripts --omit=dev \
        --no-audit --no-fund "${srcdir}/${pkgname}-${pkgver}.tgz"
}

check() {
    "${srcdir}/install/bin/zaly" --version
    "${srcdir}/install/bin/zaly" --help
}

package() {
    install -d "${pkgdir}/usr"
    cp -a --no-preserve=ownership "${srcdir}/install/." "${pkgdir}/usr/"

    install -Dm644 "${pkgdir}/usr/lib/node_modules/@zaly/cli/LICENSE" \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
