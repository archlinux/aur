# Maintainer: aevre <immort521+aur@gmail.com>

pkgname=zaly-bin
pkgver=0.15.0
pkgrel=1
pkgdesc='Terminal coding agent with instant resume and TypeScript plugins'
arch=('x86_64' 'aarch64')
url='https://github.com/folke/zaly'
license=('MIT')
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
sha256sums=('f4f7708787f81365d72a3ccf21bf6c156d6a5382d541a0c8787515fd00de8f4f')

build() {
    npm install --global --prefix "${srcdir}/install" \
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
