# Maintainer: Atharva Potdar <atharvapotdar07@gmail.com>

pkgname=koreader-nightly-bin
pkgver=2026.07.2_423_g272019249
_realver=2026.07.2-423-g272019249
# Rewritten by CI on every run
_jobid_x86_64=19106362916
_jobid_aarch64=19106362917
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

sha256sums_x86_64=('bb4b0e01cfb491dc037e7b04b15ad63716ee6318cccd08f224eff84805151169')
sha256sums_aarch64=('e6d27e02d74dd044cbb1f056b08ae311dcbfdb878a2fabec270ff6835cdbb6e8')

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
