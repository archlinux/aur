# Maintainer: Seppia <$(base64 -d <<< 'YXJjaGxpbnV4QHNlcHBpYS5uZXQK')>

_reponame="lk-jwt-service"
pkgname="element-${_reponame}"
pkgver=0.11.0
pkgrel=1
pkgdesc='LiveKit Management Service for Element Call'
arch=(x86_64)
url='https://github.com/vector-im/lk-jwt-service/'
license=("AGPL-3")
makedepends=(rust git)
options=("!lto")
backup=(
	"etc/${_reponame}/env.conf"
)
source=(
	"https://github.com/element-hq/${_reponame}/archive/refs/tags/v${pkgver}.tar.gz"
	"${_reponame}.service"
	"env.conf"
)
sha512sums=(
	'5608dac7586600e9a6f4c4eb81078232099a2f2ee3180f8dbd115272278ac36736ea3c03ef84e2e229a18d3f871fe7795530619ab1e6830250a42d0aca1abc3f'
	'48fdad2ad2eb41fbba132cf7a8f2abe9ade07cc0d4d9a80c9a8f9180d7810dd46c41b34d889b4194756cbea15bd8d1875aa611bac4ee0cf993dcbf9079f02290'
	'6fedcc2a33105bd5050d39547947068e27dfb2f091ced8c9d4b045fad306a6df257816b3c5ccf909c9a2936dec156db0396a7d27456745fcfa72bcb5de86fcc8'
)

prepare() {
  cd ${_reponame}-${pkgver}
}

build() {
  cd ${_reponame}-${pkgver}
  cargo build --release
}

package() {
  install -vDm755 ${_reponame}-${pkgver}/target/release/lk-jwt-service -t "$pkgdir/usr/bin"
  install -vDm644 ${_reponame}.service -t "$pkgdir/usr/lib/systemd/system/"
  install -vDm644 env.conf -t "$pkgdir/etc/lk-jwt-service/"
}
