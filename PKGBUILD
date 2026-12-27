# Maintainer: Olivier Michaelis <https://github.com/oliviermichaelis/aur-packages>

pkgname=kubent-bin
pkgver=0.7.3 # renovate: datasource=github-releases depName=doitintl/kube-no-trouble
pkgrel=2
pkgdesc="Easily check your kubernetes cluster for use of deprecated APIs"
arch=('x86_64' 'aarch64')
url="https://github.com/doitintl/kube-no-trouble"
license=('MIT')
provides=("kubent=${pkgver}")
conflicts=('kubent')
options=('!strip' '!debug')

source=("kubent-${pkgver}-LICENSE::https://raw.githubusercontent.com/doitintl/kube-no-trouble/${pkgver}/LICENSE")
source_x86_64=("https://github.com/doitintl/kube-no-trouble/releases/download/${pkgver}/kubent-${pkgver}-linux-amd64.tar.gz")
source_aarch64=("https://github.com/doitintl/kube-no-trouble/releases/download/${pkgver}/kubent-${pkgver}-linux-arm64.tar.gz")

sha256sums=('95f6ea4436bccebd048f37527977b67b066e9fde7d0ed060ac56726ca5ac9bc9')
sha256sums_x86_64=('ac96ace138f18a864a6b5bd64643cecbab2887f868da35853812cfdecd307b6d')
sha256sums_aarch64=('f6f669e19414b6ea3201103791d5c0965ad5c6f20cd6efbd5265d08d7bf6e478')

package() {
  install -Dm755 kubent -t "${pkgdir}/usr/bin/"
  install -Dm644 "kubent-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
