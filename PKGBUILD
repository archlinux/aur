# Maintainer:  <cradlemann@gmail.com>
pkgname=hfdownloader
pkgver=3.6.0
pkgrel=1
pkgdesc="Simple go utility to download HuggingFace Models and Datasets"
arch=('x86_64' 'aarch64')
url="https://github.com/bodaay/HuggingFaceModelDownloader"
license=('Apache 2.0')
depends=('glibc')
provides=("${pkgname}")
conflicts=('hfdownloader-git')
_tag="v${pkgver}"

# Upstream ships prebuilt Go binaries per architecture, so nothing is compiled
# here. Only x86_64 and aarch64 are published.
case "${CARCH}" in
    x86_64)  _goarch='amd64' ;;
    aarch64) _goarch='arm64' ;;
esac
_gobin="${pkgname}-linux-${_goarch}-${_tag}"

# The binary is not an archive: makepkg downloads it as-is, no extraction.
source=("${pkgname}_LICENSE::${url}/raw/${_tag}/LICENSE")
source_x86_64=("${_gobin}::${url}/releases/download/${_tag}/hfdownloader_linux_amd64_${_tag}")
source_aarch64=("${_gobin}::${url}/releases/download/${_tag}/hfdownloader_linux_arm64_${_tag}")
sha256sums=('c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4')
sha256sums_x86_64=('82a7d2e31481cac221950105595a471917a0362965be4283d5a3382de74edcb4')
sha256sums_aarch64=('82a7d2e31481cac221950105595a471917a0362965be4283d5a3382de74edcb4')

package() {
    install -Dm755 "${srcdir}/${_gobin}" "${pkgdir}/usr/bin/${pkgname}"
    install -Dm644 "${srcdir}/${pkgname}_LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

# vim:set ts=2 sw=2 et:
