# Maintainer: agony <27015 at riseup dot net>

pkgname=pocket-tts-bin
pkgver=4.0.2
_bin=pocket-tts-4.0.1
pkgrel=1
pkgdesc="Kyutai's pocket-sized text-to-speech on the CPU, without Python (prebuilt)"
arch=('x86_64' 'aarch64')
url='https://github.com/kyutai-labs/pocket-tts'
license=('MIT')
depends=('glibc' 'libgcc' 'libstdc++')
provides=("pocket-tts=${pkgver}")
conflicts=('pocket-tts')
_release="${url}/releases/download/v${pkgver}"
# v4.0.0 and v4.0.1 publish different files under one asset name, so the
# saved name holds pkgver as well as _bin. It starts with pkgname, since
# pocket-tts-${pkgver} is the text of _bin when both versions are equal
source_x86_64=("${pkgname}-${pkgver}-${_bin}-x86_64.tar.gz::${_release}/${_bin}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-${_bin}-aarch64.tar.gz::${_release}/${_bin}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('f89e1d3c85d5290796eb732407f3ef563243504f01473caf2c8640e5402ba79f')
sha256sums_aarch64=('ca370c546733156a4eefddab9755f0e10579f899cd43eafd966335b786f5445a')

package() {
  cd "${_bin}-${CARCH}-unknown-linux-gnu"
  install -Dm755 pocket-tts -t "${pkgdir}/usr/bin"
  install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
