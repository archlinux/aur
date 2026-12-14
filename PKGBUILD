# Maintainer: Atharva Potdar <atharvapotdar07@gmail.com>

pkgname=koreader-nightly-bin
pkgver=2026.07.2_415_ga0c09f0d9
_realver=2026.07.2-415-ga0c09f0d9
# Rewritten by CI on every run
_jobid_x86_64=18936571499
_jobid_aarch64=18936571500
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

sha256sums_x86_64=('2cefef30322a13a3ef9758066baab299c013ae8acce297457a5092daf89b449d')
sha256sums_aarch64=('ef7f7472cb78c17cb39b529e185bac7be0c354b3adc9f3c42d59f4789fdbfc95')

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
