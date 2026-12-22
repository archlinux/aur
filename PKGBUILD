# Maintainer: cgar <notify-cgar -AT- outlook -DOT- com>

pkgname='nkit-common'
pkgver='3.2.5'
pkgrel=1

_pkgname='NKit'

pkgdesc='Common files for all the nkit packages.'
arch=('x86_64')
url='https://github.com/Nanook/NKit'
license=('MIT')

source=(
  "${_pkgname,,}-${pkgver}.tar.gz::${url}/archive/v${pkgver}.tar.gz"
)

b2sums=(
  7ea09e825fb1b97c71bc6ac411ce8ee397cfe955471c643cd400434ce9e45b9a0600a9cecfa6fb969e61ec0bde492a189119ffc1319dc4fc93d88611c70fcc04
)

package() {
  cd "$srcdir/${_pkgname}-${pkgver}"
  install -Dm644 'LICENSE'           "$pkgdir/usr/share/licenses/${_pkgname,,}/LICENSE"
  install -Dm644 'README.md'         "$pkgdir/usr/share/doc/${_pkgname,,}/README.md"
  install -Dm644 'RELEASE_NOTES.md'  "$pkgdir/usr/share/doc/${_pkgname,,}/RELEASE_NOTES.md"

  install -Dm644 'NKitApp/defaults/nkit.yaml' "$pkgdir/usr/share/${_pkgname,,}/nkit.yaml"

  cd 'NKit/defaults/fix'
  for fix_file in *.yaml; do
    install -Dm644 "$fix_file" "$pkgdir/usr/share/${_pkgname,,}/fix/$fix_file"
  done
}
