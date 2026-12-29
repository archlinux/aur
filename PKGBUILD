# Maintainer: Atharva Potdar <atharvapotdar07@gmail.com>

pkgname=koreader-nightly-bin
pkgver=2026.07.2_464_g02980a81c
_realver=2026.07.2-464-g02980a81c
# Rewritten by CI on every run
_jobid_x86_64=19377131375
_jobid_aarch64=19377131376
_pkgrel_x86_64=1
_pkgrel_aarch64=1
pkgrel=1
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

sha256sums_x86_64=('1bbaed78f0c3477999903ef76923a69b4da41f2ca77faebb821a3b4bd0b868e8')
sha256sums_aarch64=('29278938eff2008826f8def84df0ac8c5b2419c685b8bacfc56473ca5b820996')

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
