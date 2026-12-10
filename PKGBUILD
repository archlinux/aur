# Maintainer: Ben Towali <ben@bentowali.com>

pkgname=raindrop
pkgver='5.8.7'
pkgrel=1
pkgdesc="All-in-one bookmark manager"
arch=('x86_64' 'aarch64')
url="https://raindrop.io"
license=('MIT')
depends=()
makedepends=()
provides=(raindrop)

source_x86_64=('raindrop-amd64.deb::https://github.com/raindropio/desktop/releases/download/v5.8.7/Raindrop-amd64.deb' 'raindrop.desktop')
sha256sums_x86_64=('5371e8d0bb6722fef42e89f58dbb7a4c278f1fba0079d4dd444a02b5c65a9b1d' 'SKIP')

source_arm64=('raindrop-arm64.dev::https://github.com/raindropio/desktop/releases/download/v5.8.7/Raindrop-arm64.deb' 'raindrop.desktop')
sha256sums_aarch64=('5721bd7531bcf6432f2b4cf36f88d8b205848c55f8e15a14e4774e2462d51528' 'SKIP')

prepare() {
  echo "Extracting .deb"
  mkdir "${pkgname}-data"
  tar -xf data.tar.xz -C raindrop-data
}

package() {
  cd "${pkgname}-data"

  install -d "${pkgdir}/opt/${pkgname}"

  cp -r opt/Raindrop.io/. "${pkgdir}/opt/${pkgname}"
  install -Dm644 "../${pkgname}.desktop" "${pkgdir}/usr/share/applications/${pkgname}.desktop"

  for _icons in 16 32 48 64 128 256 512; do
		install -Dm644 "usr/share/icons/hicolor/${_icons}x${_icons}/apps/${pkgname}.png" "${pkgdir}/usr/share/icons/hicolor/${_icons}x${_icons}/apps/${pkgname}.png"
  done
}
