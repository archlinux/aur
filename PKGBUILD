# Maintainer: Atharva Potdar <atharvapotdar07@gmail.com>

pkgname=koreader-nightly-bin
pkgver=2026.07.2_359_gb32d91a7c
_realver=2026.07.2-359-gb32d91a7c
_pkgrel_x86_64=1
_pkgrel_aarch64=1
pkgrel=3
pkgdesc="An ebook reader application supporting PDF, DjVu, EPUB, FB2 and many more formats (Nightly Build)"
arch=('x86_64' 'aarch64')
url="https://github.com/koreader/koreader/"
license=('AGPL3')

provides=('koreader')
conflicts=('koreader' 'koreader-bin')

depends=('sdl3' 'noto-fonts' 'ttf-droid')
options=('!strip' '!debug')

# These lines are fully rewritten by CI on every run.
source_x86_64=("koreader-nightly-x86_64-${pkgver}.deb::https://gitlab.com/koreader/nightly-builds/-/jobs/18460744211/artifacts/raw/koreader/koreader_2026.07.2-359-gb32d91a7c-1_amd64.deb")
source_aarch64=("koreader-nightly-aarch64-${pkgver}.deb::https://gitlab.com/koreader/nightly-builds/-/jobs/18460744212/artifacts/raw/koreader/koreader_2026.07.2-359-gb32d91a7c-1_arm64.deb")

sha256sums_x86_64=('a4f64e8e3366a567889a6473417fad19e69b8cedfc82e1e542b332682e7229ed')
sha256sums_aarch64=('7b064fc92f4129b2465f961e2ff9780c8d94b86758dfac817be47df86aaf328b')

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
