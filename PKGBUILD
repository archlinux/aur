# Maintainer: a2sc <a_aur at a2sc eu>
# Contributor: Seppia <$(base64 -d <<< 'YXJjaGxpbnV4QHNlcHBpYS5uZXQK')>
#
# Arch Linux PKGBUILD for element-lk-jwt-service-bin
# https://github.com/element-hq/lk-jwt-service

_reponame="lk-jwt-service"
pkgname="element-${_reponame}-bin"
pkgver=0.10.1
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
sha512sums_x86_64=('76d6c2c36d6b316cc550f4ffedb21ffd491aa2b052804faa6a851e70d8dbb92bcaa0c87a4b31777650605848c82f64114f8dcdc84c3e9fced7e11ce2063e7927')
sha512sums_aarch64=('e3cabdf2df408e9d4c85aaa452e72c68d2c5de92a7d7bbe377941bc7edd5753d4010e8a1cae9c20c671ef0d3eb37e45e318f8e61952b9e9021e8aedd633b474f')


package() {
  install -vDm755 "${srcdir}/${_reponame}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/${_reponame}"
  install -vDm755 $srcdir/${_reponame} -t "$pkgdir/usr/bin"
  install -vDm644 ${_reponame}.service -t "$pkgdir/usr/lib/systemd/system/"
  install -vDm644 env.conf -t "$pkgdir/etc/lk-jwt-service/"
}

