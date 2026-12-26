# Maintainer: Dimariqe <dimariqe at gmail dot com>
#
# AUR package `torcp-bin`: the binaries of a GitHub release. pkgver and the checksums are set
# by .github/workflows/aur.yml when a release is published.

pkgname=torcp-bin
pkgver=0.1.0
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
sha256sums_x86_64=('4e80d1be5bfcc9cb1c1b9e0210646cdc002c34564a144cd194b0087f9dfc57e5')
sha256sums_aarch64=('e67819c20d59babf61a53eb4c830ec0c76029677cc829ca034104daa76e49b53')

package() {
  cd "torcp-${pkgver}-${CARCH}-linux"
  install -Dm755 torcp "${pkgdir}/usr/bin/torcp"
  install -Dm644 torcp.desktop "${pkgdir}/usr/share/applications/torcp.desktop"
  install -Dm644 torcp.svg "${pkgdir}/usr/share/icons/hicolor/scalable/apps/torcp.svg"
  install -Dm644 torcp.png "${pkgdir}/usr/share/icons/hicolor/64x64/apps/torcp.png"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
