# Maintainer: Aria Vesta <dev@ariavesta.com>
pkgname=kei-cli-bin
_pkgname=kei-cli
pkgver=0.6.7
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
sha256sums_x86_64=('9510a8479e6354567acfbab70986d1d28a0da35efd0045a2accd2d6edfc809bc')
sha256sums_aarch64=('a2ee0d5795483cd878b594318e89c287629e622f19189eed1b425950b62b97b9')

package() {
    install -Dm755 kei "${pkgdir}/usr/bin/kei"
    install -Dm755 kei-proxy "${pkgdir}/usr/bin/kei-proxy"
    install -Dm644 README.md "${pkgdir}/usr/share/doc/${_pkgname}/README.md"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
