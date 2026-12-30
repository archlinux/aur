# Maintainer: GoodbyeNJN <cc at fuckwall dot cc>
# Maintainer: Aron Young <tkf6fkt at gmail dot com>
# Contributor: asukaminato <i at asukaminato dot eu dot org>

pkgname='deeplx-bin'
_binname='deeplx'
pkgver=1.3.3
pkgrel=1
pkgdesc='DLX - Self-hosted translation API server. Unofficial; not affiliated with DeepL SE'
arch=('x86_64' 'i686' 'aarch64' 'mips')
url='https://github.com/OwO-Network/DLX'
_reponame='OwO-Network/DLX'
license=('MIT')
provides=("${_binname}")
conflicts=("${_binname}" "${_binname}-git" 'dlx')
install="${pkgname}.install"
source=(
    "https://raw.githubusercontent.com/${_reponame}/refs/tags/v${pkgver}/deeplx.service"
    "https://raw.githubusercontent.com/${_reponame}/refs/tags/v${pkgver}/LICENSE"
)
source_x86_64=("${_binname}-x86_64-${pkgver}::https://github.com/${_reponame}/releases/download/v${pkgver}/deeplx_linux_amd64")
source_aarch64=("${_binname}-aarch64-${pkgver}::https://github.com/${_reponame}/releases/download/v${pkgver}/deeplx_linux_arm64")
source_i686=("${_binname}-i686-${pkgver}::https://github.com/${_reponame}/releases/download/v${pkgver}/deeplx_linux_386")
source_mips=("${_binname}-mips-${pkgver}::https://github.com/${_reponame}/releases/download/v${pkgver}/deeplx_linux_mips")

sha256sums=(
    'c78a8ea845bc8c2312a378b1d26e9d631a38022921a8ea193017f46015969654'
    '07d8087d9d722927de7a76beea85fae9f23348ce410aea1daf9159bdc7ae76c7'
)
sha256sums_x86_64=('2ce709b8a681d0bb01c6be03eb861625278c74a2edc417119bf064b64eec7c95')
sha256sums_i686=('8d292532e1186241d7235bb9c7fd5e66f7a4981ee5f470eec2f362bf9dc7430e')
sha256sums_aarch64=('a3fd21d23d738febf6c54e8d1848d02efbbb17c271e0761c15a85968e8ee6ac2')
sha256sums_mips=('74cbd385fa933e0e7c719f76bd3a440e78e277b1d248e1b13607ad36dbe1f09c')

package() {
    install -Dm755 "${_binname}-${CARCH}-${pkgver}" "${pkgdir}/usr/bin/${_binname}"
    install -Dm644 deeplx.service -t "${pkgdir}/usr/lib/systemd/system/"
    install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
