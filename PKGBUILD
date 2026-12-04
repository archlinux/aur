# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=unbrowse-bin
pkgver=13.22.0
pkgrel=1
pkgdesc="Let AI agents use websites through learned HTTP requests instead of a browser"
arch=('x86_64' 'aarch64')
url="https://github.com/unbrowse-ai/unbrowse"
license=('Apache-2.0')
depends=('glibc' 'libgcc' 'libstdc++' 'sh')
optdepends=('foundry-bin: Anvil, the local chain the node uses for payments'
            'gtk4: unbrowse-window')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug' '!strip')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/unbrowse-ai/unbrowse/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/unbrowse-${pkgver}-linux-x64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/unbrowse-${pkgver}-linux-arm64.tar.gz")
sha256sums=('ac465787cabc55f2f73df4ca84b41da614bf145df353bb826390ee71520ea2be')
sha256sums_x86_64=('d6712214d63956544c308ab3b5c2dad1011904fd96cd3b2b985b6d007d944777')
sha256sums_aarch64=('ae98d1a8d4aa46866f10a2d08f6b362b047ea04c9fdeed5e2a5f2fe0f34af97a')

package() {
  local _arch _bin
  case "${CARCH}" in
    x86_64) _arch=x64 ;;
    aarch64) _arch=arm64 ;;
  esac
  # Since 13.x the four programs look for each other beside themselves, so they
  # stay together in one directory; /usr/bin gets small launchers.
  cd "unbrowse-${pkgver}-linux-${_arch}"
  for _bin in unb unbrowse-node unbrowse-window agent-browser; do
    install -Dm755 "${_bin}" -t "${pkgdir}/usr/lib/unbrowse"
  done
  for _bin in unb unbrowse-node unbrowse-window; do
    printf '#!/bin/sh\nexec /usr/lib/unbrowse/%s "$@"\n' "${_bin}" > "${_bin}.launcher"
    install -Dm755 "${_bin}.launcher" "${pkgdir}/usr/bin/${_bin}"
  done
  install -Dm644 README.md -t "${pkgdir}/usr/share/doc/${pkgname}"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
