# Maintainer: Dennis Fink <me+coding@dennisfink.me>

pkgname=transcode.sh
pkgver=3.0.0
pkgrel=1
pkgdesc="Batch transcode media files using FFmpeg"
arch=('any')
url="https://git.dennisfink.me/transcode.sh"
license=('BSD-3-Clause')
depends=('bash>=4.4' 'coreutils' 'ffmpeg')
makedepends=('gzip')
optdepends=('yq: read TOML configuration files with tomlq')
source=("${url}/snapshot/${pkgname}-${pkgver}.tar.gz")
sha256sums=('c2930315e11513813d8cc9e820de2db8fa1d49f48880435fe43da633fac26913')

check() {
  cd "${srcdir}/${pkgname}-${pkgver}"

  ./tests/build.sh
  ./tests/media.sh
}

prepare() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  gzip -c transcode.sh.1 >transcode.sh.1.gz
}

build() {
  cd "${srcdir}/${pkgname}-${pkgver}"

  PREFIX=/usr ./build.sh build
}

package() {
  cd "${srcdir}/${pkgname}-${pkgver}"

  PREFIX=/usr DESTDIR="$pkgdir" ./build.sh install

  install -D --mode=644 transcode.sh.1.gz \
    "${pkgdir}/usr/share/man/man1/transcode.sh.1.gz"
  install -D --mode=644 transcode.sh.bash-completion.sh \
    "${pkgdir}/usr/share/bash-completion/completions/transcode.sh"
  install -D --mode=644 LICENSES/BSD-3-Clause.txt \
    "${pkgdir}/usr/share/licenses/${pkgname}/BSD-3-Clause.txt"

  install -D --mode=644 --target-directory="${pkgdir}/usr/share/${pkgname}/presets" \
    contrib/presets/*.sh
}

# vim:set ts=2 sw=2 et:
