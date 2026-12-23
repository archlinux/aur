# Maintainer: Atharva Potdar <atharvapotdar07@gmail.com>

pkgname=koreader-nightly-bin
pkgver=2026.07.2_439_g7bf98a874
_realver=2026.07.2-439-g7bf98a874
# Rewritten by CI on every run
_jobid_x86_64=19245293395
_jobid_aarch64=19245293396
_pkgrel_x86_64=1
_pkgrel_aarch64=1
pkgrel=2
pkgdesc="An ebook reader application supporting PDF, DjVu, EPUB, FB2 and many more formats (Nightly Build)"
arch=('x86_64' 'aarch64')
url="https://github.com/koreader/koreader/"
license=('AGPL3')

provides=('koreader')
conflicts=('koreader' 'koreader-bin')

depends=('sdl3' 'noto-fonts' 'ttf-droid')
options=('!strip' '!debug')

_baseurl="https://gitlab.com/koreader/nightly-builds/-/jobs"
source_x86_64=("koreader-nightly-x86_64-${pkgver}.deb::${_baseurl}/${_jobid_x86_64}/artifacts/raw/koreader/koreader_${_realver}-${_pkgrel_x86_64}_amd64.deb")
source_aarch64=("koreader-nightly-aarch64-${pkgver}.deb::${_baseurl}/${_jobid_aarch64}/artifacts/raw/koreader/koreader_${_realver}-${_pkgrel_aarch64}_arm64.deb")

sha256sums_x86_64=('831384d91d6bd2c7f4c29f299104fa0f3d12c14382fb665c8429e55563351b1c')
sha256sums_aarch64=('3be03e509a85b832bf2be6ac19ce2ecd5d4f5887ea212eefd549ecafbb9f28b5')

prepare() {
  rm -rf "${srcdir}/dpkgdir"
  mkdir -p "${srcdir}/dpkgdir"

  cd "${srcdir}"

  ar x "koreader-nightly-${CARCH}-${pkgver}.deb"

  DATA_ARCHIVE=$(ls data.tar.*)
  tar -xf "$DATA_ARCHIVE" -C "${srcdir}/dpkgdir"
}

package() {
  cp -r "${srcdir}/dpkgdir"/* "${pkgdir}"
}
