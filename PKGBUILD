# Maintainer: buding <1259085392z@gmail.com>
pkgname=astrbot-desktop-bin
pkgver=4.30.5
pkgrel=3
pkgdesc='AstrBot desktop application (official prebuilt binaries)'
arch=('x86_64' 'aarch64')
url='https://github.com/AstrBotDevs/AstrBot-desktop'
license=('AGPL-3.0-only')
depends=('gtk3' 'webkit2gtk-4.1' 'libayatana-appindicator' 'gcc-libs' 'glibc')
provides=('astrbot-desktop')
conflicts=('astrbot-desktop')
options=('!strip' '!debug')
# The license is pinned independently of release tags, which may not carry source.
source=('AstrBot-LICENSE::https://raw.githubusercontent.com/AstrBotDevs/AstrBot-desktop/6cf79c322190299f0d83cb2f9001984655fcd88d/LICENSE')
sha256sums=('0d96a4ff68ad6d4b6f1f30f713b18d5184912ba8dd389f86aa7710db079abcb0')
source_x86_64=("AstrBot_${pkgver}-${pkgrel}_linux_amd64.deb::${url}/releases/download/v${pkgver}/AstrBot_${pkgver}_linux_amd64.deb")
sha256sums_x86_64=('f5565c01153906b2fe08afbbd290a12003f655d9f0ca72d5d117f88853232a3d')
source_aarch64=("AstrBot_${pkgver}-${pkgrel}_linux_arm64.deb::${url}/releases/download/v${pkgver}/AstrBot_${pkgver}_linux_arm64.deb")
sha256sums_aarch64=('e4b7ed7a30266ffe76339d79530699a63790a5810a0863ad9f54fa873444750a')
noextract=("AstrBot_${pkgver}-${pkgrel}_linux_amd64.deb" "AstrBot_${pkgver}-${pkgrel}_linux_arm64.deb")

package() {
  local debarch
  case "$CARCH" in
    x86_64) debarch=amd64 ;;
    aarch64) debarch=arm64 ;;
    *) return 1 ;;
  esac
  # Stream only the payload; Debian maintainer scripts must never run.
  bsdtar -xOf "$srcdir/AstrBot_${pkgver}-${pkgrel}_linux_${debarch}.deb" 'data.tar.*' |
    bsdtar -xf - -C "$pkgdir"
  install -Dm644 "$srcdir/AstrBot-LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
