# Maintainer: dzhi <0xdzhi@pm.me>
# Contributor: mhdi
# Contributor: Alexis Janon <kardyne -at- gmail -dot- com>

pkgname=ttf-tabler-icons
pkgver=3.65.0
pkgrel=1
pkgdesc="A set of free MIT-licensed high-quality icons"
arch=('any')
url="https://github.com/tabler/tabler-icons"
license=('MIT')

source=("https://registry.npmjs.org/@tabler/icons-webfont/-/icons-webfont-${pkgver}.tgz"
  "${pkgname}-LICENSE::https://raw.githubusercontent.com/tabler/tabler-icons/v${pkgver}/LICENSE")
sha256sums=('826ca38d5bebb8351d399706c09df06a92f4b37a5c8a9745bc0a98d9e0dd4579'
            'b740a1d46122672da62833e97f7e7c8a13fa85cbc7445b584b297cc00dde93db')

package() {
  install -Dm644 package/dist/fonts/*.ttf -t "${pkgdir}/usr/share/fonts/TTF"
  install -Dm644 "${pkgname}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
