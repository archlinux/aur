# Maintainer: cgar <notify-cgar -AT- outlook -DOT- com>

pkgname='nkit-common'
pkgver='3.2.2'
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
  c6189dd319b1f323d3332bbfca1661e889de7f0a055e6696f900011be3bd903af53f126ee2e8df520e4acc8747062cc8660a30ac50803e95cbfa1f704fa956e7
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
