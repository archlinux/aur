# Maintainer: Guru <anjanaya@gmail.com>
pkgname=epinio-bin
pkgver=1.14.4
pkgrel=1
pkgdesc="Opinionated platform that runs on Kubernetes that takes you from App to URL in one step"
arch=('x86_64' 'aarch64')
url="https://epinio.io"
license=('Apache-2.0')
depends=('glibc')
provides=('epinio')
conflicts=('epinio')
source=("LICENSE-${pkgver}::https://raw.githubusercontent.com/epinio/epinio/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::https://github.com/epinio/epinio/releases/download/v${pkgver}/epinio-linux-x86_64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::https://github.com/epinio/epinio/releases/download/v${pkgver}/epinio-linux-arm64")
noextract=("${pkgname}-${pkgver}-x86_64" "${pkgname}-${pkgver}-aarch64")
sha256sums=('c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4')
sha256sums_x86_64=('37342fed4bccbee10e5c1df7be91062d194418ec0e6377a70d36cfc667380e66')
sha256sums_aarch64=('b4bec2ddda3afa0ae2e5af44308f90c3872490834e9bfe58d9400590c4c91a9c')

package() {
    install -Dm755 "${srcdir}/${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/epinio"
    install -Dm644 "${srcdir}/LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

    "${pkgdir}/usr/bin/epinio" completion bash | install -Dm644 /dev/stdin "${pkgdir}/usr/share/bash-completion/completions/epinio"
    "${pkgdir}/usr/bin/epinio" completion zsh  | install -Dm644 /dev/stdin "${pkgdir}/usr/share/zsh/site-functions/_epinio"
    "${pkgdir}/usr/bin/epinio" completion fish | install -Dm644 /dev/stdin "${pkgdir}/usr/share/fish/vendor_completions.d/epinio.fish"
}
