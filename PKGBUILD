pkgname=prizrak-box-bin
pkgver=2.0.0
pkgrel=1
pkgdesc="A Simple Mihomo GUI (prebuilt Rust + Slint build)"
arch=('aarch64' 'x86_64')
url="https://github.com/legiz-ru/Prizrak-Box"
license=('GPL-3.0-only')
provides=('prizrak-box')
conflicts=('prizrak-box')
depends=('gtk3' 'libayatana-appindicator' 'libxkbcommon' 'libxkbcommon-x11' 'fontconfig' 'alsa-lib' 'polkit' 'xdg-utils')
options=('!strip' '!debug')
install=prizrak-box.install
noextract=("prizrak-box-2.0.0-aarch64.tar.zst" "prizrak-box-2.0.0-x86_64.tar.zst")
source_aarch64=("prizrak-box-2.0.0-aarch64.tar.zst::https://github.com/legiz-ru/Prizrak-Box/releases/download/v2.0.0/linux-arm64-aur.tar.zst")
source_x86_64=("prizrak-box-2.0.0-x86_64.tar.zst::https://github.com/legiz-ru/Prizrak-Box/releases/download/v2.0.0/linux-amd64-aur.tar.zst")
sha256sums_aarch64=('e6bc5168c51f7b0f6a3f1eef14bfba35d2178fed27b9a5f84c596a20c023ee46')
sha256sums_x86_64=('899552a1a24ad50c06a6a373cd57c1711cb98b6bd2e52f97e0f71c0152adceb8')

# The source is the release's pacman package. It goes straight into
# $pkgdir: makepkg and AUR helpers keep $srcdir between builds, so
# copying usr/ from there also packs files of older versions.
package() {
  bsdtar -xpf "${srcdir}/prizrak-box-${pkgver}-${CARCH}.tar.zst" -C "${pkgdir}" usr
}
