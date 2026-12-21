# Maintainer: Ali Mohammad Pur <totally@fakegmail.ch>

pkgname=ladybird-bin
pkgver=2026.51.2
_debrel=1~ubuntu26.04
pkgrel=1
pkgdesc='Truly independent web browser (alpha release)'
arch=(x86_64 aarch64)
url='https://ladybird.org'
license=(BSD-2-Clause)
depends=(gcc-libs glib2 glibc libdrm libglvnd libpipewire libpulse libxcb qt6-base qt6-positioning ttf-liberation vulkan-icd-loader wayland xcb-util-wm)
optdepends=('ffmpeg: additional media codecs')
provides=(ladybird)
conflicts=(ladybird)
options=('!strip' '!debug')
source=("LICENSE-${pkgver}::https://raw.githubusercontent.com/LadybirdBrowser/ladybird/${pkgver}/LICENSE")
source_x86_64=("https://apt.ladybird.org/pool/main/l/ladybird/ladybird_${pkgver}-${_debrel}_amd64.deb"{,.asc})
source_aarch64=("https://apt.ladybird.org/pool/main/l/ladybird/ladybird_${pkgver}-${_debrel}_arm64.deb"{,.asc})
validpgpkeys=('4F3D5DFE64EBD9BB35D58FBDCF9EF7324C4B27AE') # Ladybird APT repository <https://apt.ladybird.org/ladybird.asc>
noextract=("ladybird_${pkgver}-${_debrel}_amd64.deb" "ladybird_${pkgver}-${_debrel}_arm64.deb")
sha256sums=('275f18944ac7ba41acabbb468387c1c9e8e2f81f7d49e6442dafe37c25ffeea7')
sha256sums_x86_64=('f56ad65ffa14df85af7cf2b7b93c078996ef1b7bfe900a5e7a3ff55b5e05461d'
                   'SKIP')
sha256sums_aarch64=('6298d7f133b6bd380000b5f7c4668624e075c5b1bcb030de2e0f70391313e8bd'
                    'SKIP')

package() {
  local _debarch=amd64
  [[ $CARCH == aarch64 ]] && _debarch=arm64

  bsdtar -xOf "ladybird_${pkgver}-${_debrel}_${_debarch}.deb" 'data.tar.*' | bsdtar -xf - -C "${pkgdir}"

  rm "${pkgdir}/opt/ladybird/share/Lagom/package-format" # No 'apt update' here.

  install -Dm644 "LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
