# Maintainer: GoodbyeNJN <cc at fuckwall dot cc>
# Maintainer: Aron Young <tkf6fkt at gmail dot com>
# Contributor: asukaminato <i at asukaminato dot eu dot org>

pkgname='deeplx-bin'
_binname='deeplx'
pkgver=1.3.2
pkgrel=1
pkgdesc='DLX - Self-hosted translation API server. Unofficial; not affiliated with DeepL SE'
arch=('x86_64' 'i686' 'aarch64' 'mips')
url='https://github.com/OwO-Network/DLX'
_reponame='OwO-Network/DLX'
license=('MIT')
provides=("${_binname}")
conflicts=("${_binname}" "${_binname}-git" 'dlx')
install="${pkgname}.install"
source=("https://raw.githubusercontent.com/${_reponame}/refs/tags/v${pkgver}/deeplx.service"
        "https://raw.githubusercontent.com/${_reponame}/refs/tags/v${pkgver}/LICENSE")

source_x86_64=("${_binname}-x86_64-${pkgver}::https://github.com/${_reponame}/releases/download/v${pkgver}/deeplx_linux_amd64")
source_aarch64=("${_binname}-aarch64-${pkgver}::https://github.com/${_reponame}/releases/download/v${pkgver}/deeplx_linux_arm64")
source_i686=("${_binname}-i686-${pkgver}::https://github.com/${_reponame}/releases/download/v${pkgver}/deeplx_linux_386")
source_mips=("${_binname}-mips-${pkgver}::https://github.com/${_reponame}/releases/download/v${pkgver}/deeplx_linux_mips")

sha256sums=('c78a8ea845bc8c2312a378b1d26e9d631a38022921a8ea193017f46015969654'
            '07d8087d9d722927de7a76beea85fae9f23348ce410aea1daf9159bdc7ae76c7')
sha256sums_x86_64=('fa4389646f6a2a8b97f7bdaa976ca1dbbb00e8c9deab80aaea84edb56311cd0d')
sha256sums_i686=('7604c70060e3c0f53126558bfd491c7ef3457b107be335c48a4b964cd5e34b18')
sha256sums_aarch64=('dc474f7b19620f6c5cba76f9bbfcba96a8aa6fb3dc9557ee1a382ea5f7659663')
sha256sums_mips=('8d97c912cbb4a3800a843668126bb73c55012c097fa816f7f11df488f29711b3')


package() {
	install -Dm755 "${_binname}-${CARCH}-${pkgver}" "${pkgdir}/usr/bin/${_binname}"
	install -Dm644 deeplx.service -t "${pkgdir}/usr/lib/systemd/system/"
	install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
