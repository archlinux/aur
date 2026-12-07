# Maintainer: Felipe BF <fprgw32 at gmail dot com>
# Contributor: Rooki <aur at rooki dot xyz>
# Contributor: Rafael Dominiquini <rafaeldominiquini at gmail dot com>
# Contributor: Carlo Cabanilla <carlo.cabanilla@gmail.com>

_name=cs-script
pkgname="${_name}-bin"
pkgver=4.14.14.0
pkgrel=3
pkgdesc="Run C# sources like scripts"
arch=('any')
url="https://github.com/oleg-shilo/${_name}"
license=('MIT')
provides=("${_name}")
conflicts=("${_name}")
depends=('sh' 'dotnet-sdk-10.0')

source=(
  "${url}/releases/download/v${pkgver}/${_name}.linux.v${pkgver}.7z"
  "${url}/blob/v${pkgver}/LICENSE"
  "css.sh"
)
sha256sums=('9c9fb2431c1295e143cb9d201c508f39c33b5d8a222309c1cf19d257aa03575c'
            '4e91a26c6578de60de3c7f14d8880f6ebb63e64214703d6582061eceeb62115a'
            'a7379f0421f2e30dae04fafa3f148f0efbaf8b0d15af05fb78c2fefa6a6c85a6')

package() {
  install -dm755 "${pkgdir}/usr/share/${_name}"
  cp -rf cscs.dll cscs.runtimeconfig.json "${pkgdir}/usr/share/${_name}"

  install -Dm755 css.sh "${pkgdir}/usr/bin/css"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

