# Maintainer: darkmagicsauce <caitlyn dot williams at proton dot me>
# shellcheck shell=bash disable=SC2034,SC2154,SC2164

pkgname=yaabsa-bin
pkgver=1.18.1
pkgrel=1
pkgdesc="Unofficial feature rich, responsive, modern client for Audiobookshelf"
arch=('x86_64' 'aarch64')
url="https://github.com/Vito0912/yaabsa"
license=('AGPL-3.0-only')
provides=("${pkgname%-bin}=${pkgver}")
conflicts=("${pkgname%-bin}")
options=('strip' '!libtool' '!staticlibs' '!emptydirs')

depends=('libmpv.so'
	'libsecret'
	'gtk3'
	'libayatana-indicator'
	'libayatana-appindicator'
	'hicolor-icon-theme')
install=yaabsa.install

source_x86_64=("${pkgname}-${pkgver}-x86_64.deb::${url}/releases/download/v${pkgver}/linux-deb-x86_64-yaabsa_v${pkgver}_amd64.deb")
source_aarch64=("${pkgname}-${pkgver}-aarch64.deb::${url}/releases/download/v${pkgver}/linux-deb-aarch64-yaabsa_v${pkgver}_arm64.deb")

package() {
  bsdtar -xvf "${srcdir}"/data.tar.zst -C "${pkgdir}"
  install -dm755 "${pkgdir}/usr/bin/"
  ln -srv "${pkgdir}/usr/share/yaabsa/yaabsa" "${pkgdir}/usr/bin/yaabsa"
}

sha256sums_x86_64=('349ff535748e3775f6c4bf8c5d3f4c86ea17f8edc09bf9d6623a3e39ee1aeaca')
sha256sums_aarch64=('82ff9fa572bc07be127e658355548cdbc0689e468e9268b7b5239321c05c3a6e')
