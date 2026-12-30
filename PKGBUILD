# Maintainer: Dimariqe <dimariqe at gmail dot com>
#
# AUR package `torcp-bin`: the binaries of a GitHub release. pkgver and the checksums are set
# by .github/workflows/aur.yml when a release is published.

pkgname=torcp-bin
pkgver=0.1.1
pkgrel=1
pkgdesc='Control panel for the Tor client: bridges, relays, circuits and exit proxies (release binary)'
arch=('x86_64' 'aarch64')
url='https://github.com/auf-gg/torcp'
license=('MIT')
depends=(
  'gcc-libs'
  'glibc'
  'hicolor-icon-theme'
  'libglvnd'
  'libx11'
  'libxcursor'
  'libxi'
  'libxkbcommon'
  'libxkbcommon-x11'
  'tor'
  'wayland'
)
optdepends=(
  'obfs4proxy: obfs4 bridges'
  'snowflake-pt-client: snowflake bridges'
  'xdg-utils: open folders and links'
)
provides=("torcp=${pkgver}")
conflicts=('torcp')
options=('!strip' '!debug')
source_x86_64=("${url}/releases/download/v${pkgver}/torcp-${pkgver}-x86_64-linux.tar.gz")
source_aarch64=("${url}/releases/download/v${pkgver}/torcp-${pkgver}-aarch64-linux.tar.gz")
sha256sums_x86_64=('c9a1d29accf95f01f2b0e47a1e66c63da69c999dfd269bbe7db965f54a0df922')
sha256sums_aarch64=('af76358cd68484bb971eeb8ab16056cfeb45bcf754e001dfb95df034a5f69a29')

package() {
  cd "torcp-${pkgver}-${CARCH}-linux"
  install -Dm755 torcp "${pkgdir}/usr/bin/torcp"
  install -Dm644 torcp.desktop "${pkgdir}/usr/share/applications/torcp.desktop"
  install -Dm644 torcp.svg "${pkgdir}/usr/share/icons/hicolor/scalable/apps/torcp.svg"
  install -Dm644 torcp.png "${pkgdir}/usr/share/icons/hicolor/64x64/apps/torcp.png"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
