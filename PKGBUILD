# Maintainer: Atharva Potdar <atharvapotdar07@gmail.com>

pkgname=koreader-nightly-bin
pkgver=2026.07.2_417_gfa594c68e
_realver=2026.07.2-417-gfa594c68e
# Rewritten by CI on every run
_jobid_x86_64=18981069495
_jobid_aarch64=18981069496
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

sha256sums_x86_64=('97675e9c6adee6d71bc46549c05d9152cc636fea69742dcd708b8f1085e01669')
sha256sums_aarch64=('774d6b3ae1f4c44d1e4cb1c5c05269e1615ea89d3b21a8a87eaa76b3ef77fc3f')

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
