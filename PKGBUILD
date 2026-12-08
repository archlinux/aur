# Maintainer: Serge <arch@phnx47.net>

# Auto Upgrade: https://github.com/phnx47/pkgbuilds

_pkgname=solidity
pkgname="${_pkgname}-bin"
pkgver=0.9.0
pkgrel=1
pkgdesc='Smart contract programming language'
arch=('x86_64' 'aarch64')
url='https://github.com/argotorg/solidity'
license=('GPL-3.0-or-later')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
source_x86_64=("solc-static-${pkgver}-${arch[0]}.bin::${url}/releases/download/v${pkgver}/solc-static-linux")
source_aarch64=("solc-static-${pkgver}-${arch[1]}.bin::${url}/releases/download/v${pkgver}/solc-static-linux-arm")
sha512sums_x86_64=('e9008e07d5f2c1bb4851b0635e52973a1e0087df71f03b1d948e425a4c46066b7870ce5be10502f9373ce742d397457fd994ca94e8f3dde62a61a5c68129ac25')
sha512sums_aarch64=('21ba6128a8fbc816efd0367188542d310ce6ac224d8e21aba924b996ee32080ec00eb4f2cbfaac8ed98c7b211314ceb173f70cb84677dec5aeea09d2139832e6')

package() {
  install -Dm755 "solc-static-${pkgver}-${CARCH}.bin" "${pkgdir}/usr/bin/solc"
}
