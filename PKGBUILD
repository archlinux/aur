# Maintainer: Glucy2 <glucy-2@outlook.com>

_pkgname=vkpeak
pkgname=${_pkgname}-bin
pkgver="20260527"
pkgrel="1"
pkgdesc="A tool which profiles Vulkan devices to find their peak capacities. (Binary Package)"
arch=("x86_64")
url="https://github.com/nihui/vkpeak"
license=("MIT")
depends=('glibc' 'gcc-libs' 'vulkan-icd-loader')
optdepends=('vulkan-driver: Vulkan ICD driver')
conflicts=("${_pkgname}")
provides=("${_pkgname}")
options=('!strip' '!debug')

source_x86_64=("https://github.com/nihui/vkpeak/releases/download/${pkgver}/vkpeak-${pkgver}-linux.zip")

sha256sums_x86_64=('2c0970b8805726d841f39d03f8c9ec58f55925167b55ed578a3b0385937992c2')

package() {
    install -Dm0755 "${srcdir}/vkpeak-${pkgver}-linux/vkpeak" "${pkgdir}/usr/bin/vkpeak"
    install -Dm0644 "${srcdir}/vkpeak-${pkgver}-linux/README.md" "${pkgdir}/usr/share/doc/${_pkgname}/README.md"
    install -Dm0644 "${srcdir}/vkpeak-${pkgver}-linux/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
