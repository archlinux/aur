# Maintainer: cgar <notify-cgar -AT- outlook -DOT- com>

pkgname='nkit-common'
pkgver='3.2.4'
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
  63b0a3572ceed9421572b59ad7cf2437035692858c6769542a408aa49fc8d090ac98ae090ec409dc8a4102e8b517e7f7daa3625795fd9867fd898d42af16bbcb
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
