# Maintainer: Aria Vesta <dev@ariavesta.com>
pkgname=kei-cli-bin
_pkgname=kei-cli
pkgver=0.6.8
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
sha256sums_x86_64=('a772c6b7d109d91f8e723ed8de45f39d092e3a30518f01e8a09a26d5f12ff516')
sha256sums_aarch64=('052b0d67cadd04e17f30b091948f861106e64151076581a1b98e5021f15b1b5e')

package() {
    install -Dm755 kei "${pkgdir}/usr/bin/kei"
    install -Dm755 kei-proxy "${pkgdir}/usr/bin/kei-proxy"
    install -Dm644 README.md "${pkgdir}/usr/share/doc/${_pkgname}/README.md"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
