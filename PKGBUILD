# Maintainer: Vladislav Minakov <v@minakov.pro>

pkgname=grok-build
pkgver=1.0.104
pkgrel=1
pkgdesc="Grok CLI - command line interface for xAI's Grok"
arch=('x86_64' 'aarch64')
url="https://x.ai/cli"
license=('LicenseRef-xAI-Grok-CLI')
provides=('grok')
conflicts=('grok')
options=('!strip')
source_x86_64=("grok-$pkgver-x86_64::https://x.ai/cli/grok-${pkgver}-linux-x86_64")
source_aarch64=("grok-$pkgver-aarch64::https://x.ai/cli/grok-${pkgver}-linux-aarch64")
sha512sums_x86_64=('cbe86b7bb37dca819e98667aafec605ddffc68e474ae5a6d3c648f0121e5b263803601c9001dc99111bb28e68a6f8aa2d67a99d73eeee89d8413595f0a43fa0b')
sha512sums_aarch64=('5232be358498fdcc6c05a036a31898b1ce6b020286f3f794652a64301709d6dd54d99f98d832d3c2c2aefd0f9f9e660d5c9e37cba006f8c98a8aed4f63f7c616')

package() {
  local _bin
  case "$CARCH" in
    aarch64) _bin="grok-$pkgver-aarch64" ;;
    *)       _bin="grok-$pkgver-x86_64" ;;
  esac
  install -Dm755 "$_bin" "${pkgdir}/usr/bin/grok"
}
