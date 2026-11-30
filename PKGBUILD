# Maintainer: Aria Vesta <dev@ariavesta.com>
pkgname=kei-cli-bin
_pkgname=kei-cli
pkgver=0.6.1
pkgrel=1
pkgdesc="Haikei Labs CLI for signing in to Kei, running a runtime and governing coding agents, with kei-proxy (binary release)"
arch=('x86_64' 'aarch64')
url="https://haikeilabs.com"
license=('MIT')
provides=("${_pkgname}=${pkgver}" 'kei-proxy')
conflicts=("${_pkgname}" 'kei-proxy' 'kei')
install="${pkgname}.install"
options=('!strip' '!debug')
_relurl="https://kei-cli-releases.s3.us-east-1.amazonaws.com/${_pkgname}/${pkgver}"
source_x86_64=("${_pkgname}-${pkgver}-x86_64.tar.gz::${_relurl}/${_pkgname}_${pkgver}_Linux_x86_64.tar.gz")
source_aarch64=("${_pkgname}-${pkgver}-aarch64.tar.gz::${_relurl}/${_pkgname}_${pkgver}_Linux_arm64.tar.gz")
sha256sums_x86_64=('7c51de37dceaed9d67324dcfc2d56f899071a115638c50752a094f363168a416')
sha256sums_aarch64=('c66d461bc5da5232b8641ebc6ad12aea11dc75df7c2abffa40e1ad846d5f3405')

package() {
    install -Dm755 kei "${pkgdir}/usr/bin/kei"
    install -Dm755 kei-proxy "${pkgdir}/usr/bin/kei-proxy"
    install -Dm644 README.md "${pkgdir}/usr/share/doc/${_pkgname}/README.md"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
