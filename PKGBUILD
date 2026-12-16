# Maintainer Chris Werner Rau <aur@cwrau.io>

pkgname=pi-acp
pkgver=0.0.36 # renovate: datasource=npm depName=pi-acp
pkgrel=1
pkgdesc="ACP adapter for the pi coding agent"
arch=("any")
url="https://github.com/svkozak/pi-acp"
license=("MIT")
depends=("nodejs" "pi")
makedepends=("npm")
source=("https://registry.npmjs.org/${pkgname}/-/${pkgname}-${pkgver}.tgz")
noextract=("${pkgname}-${pkgver}.tgz")
sha512sums=('feff9bcd5c641c0a663d631b77595594dd83960a16675981fe7629dcaa92bc4913a53d214f7c9dbf973fe73b22ea909ce698d728637f9dabfff2192cea4f03aa')

package() {
  npm install --omit=dev -g --prefix "${pkgdir}/usr" "${srcdir}/${pkgname}-${pkgver}.tgz"

  install -Dm644 "${pkgdir}/usr/lib/node_modules/${pkgname}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

  chmod go-w -R "${pkgdir}"
}

#vim: syntax=sh
