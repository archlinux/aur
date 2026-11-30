# Maintainer: Aria Vesta <dev@ariavesta.com>
pkgname=kei-cli-bin
_pkgname=kei-cli
pkgver=0.6.2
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
sha256sums_x86_64=('8527da3cbab7fb11bcc9ddb89d25d20dabe520806b2910c354021d7d5183bf91')
sha256sums_aarch64=('7d66310d56409f496748b3e4a569bf8f7cada8960ab2ca385ee7af9895ee87b7')

package() {
    install -Dm755 kei "${pkgdir}/usr/bin/kei"
    install -Dm755 kei-proxy "${pkgdir}/usr/bin/kei-proxy"
    install -Dm644 README.md "${pkgdir}/usr/share/doc/${_pkgname}/README.md"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
