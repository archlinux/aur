# Maintainer: a2sc <a_aur at a2sc eu>
# Contributor: Seppia <$(base64 -d <<< 'YXJjaGxpbnV4QHNlcHBpYS5uZXQK')>
#
# Arch Linux PKGBUILD for element-lk-jwt-service-bin
# https://github.com/element-hq/lk-jwt-service

_reponame="lk-jwt-service"
pkgname="element-${_reponame}-bin"
pkgver=0.10.0
pkgrel=1
pkgdesc='LiveKit Management Service for Element Call'
arch=(x86_64 aarch64)
url='https://github.com/vector-im/lk-jwt-service/'
license=("AGPL-3")
conflicts=('element-lk-jwt-service')
options=(!debug)

source=(
	"${_reponame}.service"
	"env.conf"
)
source_x86_64=(
	"${_reponame}-${pkgver}-x86_64::https://github.com/element-hq/${_reponame}/releases/download/v${pkgver}/${_reponame}_linux_amd64"
)
source_aarch64=(
	"${_reponame}-${pkgver}-aarch64::https://github.com/element-hq/${_reponame}/releases/download/v${pkgver}/${_reponame}_linux_arm64"
)
backup=('etc/lk-jwt-service/env.conf')
sha512sums=('48fdad2ad2eb41fbba132cf7a8f2abe9ade07cc0d4d9a80c9a8f9180d7810dd46c41b34d889b4194756cbea15bd8d1875aa611bac4ee0cf993dcbf9079f02290'
            '5d1a093b2764cbab722652f552c229c3269b360d6d0252242280582322d8bf5b78954b57d27009a7da7afa9268377545ff8560579de54296a35c40b226bbc517')
sha512sums_x86_64=('18e17ca76e783b89ff487d4f14cb74c404b33b03b1eae63dfb24ab0bd4de3a1776a46e56d41f3973c59845c08eb09af77318ee0efa308a0d595afb353e72b313')
sha512sums_aarch64=('da3bd1c00bc1d458f35cc2ea6d474af999e4dc2ceae40570dd54e2c2290fc459f68d9e515e8d216284c1341eebdf4a0347b4bcf248ecbf0b6a6e56b886cdec16')


package() {
  install -vDm755 "${srcdir}/${_reponame}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/${_reponame}"
  install -vDm755 $srcdir/${_reponame} -t "$pkgdir/usr/bin"
  install -vDm644 ${_reponame}.service -t "$pkgdir/usr/lib/systemd/system/"
  install -vDm644 env.conf -t "$pkgdir/etc/lk-jwt-service/"
}

