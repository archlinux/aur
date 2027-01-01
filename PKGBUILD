# Maintainer: Milkii Brewster <milkii on Freenode IRC>

pkgname=wikimedia-midi-files
pkgver=2027.01.01
pkgrel=1
pkgdesc='MIDI files from the Wikimedia Commons collection'
arch=('any')
url='https://commons.wikimedia.org/wiki/Category:MIDI_files'
license=('LicenseRef-WikimediaCommonsLicenses')
groups=('midi-files')
source=("https://github.com/mxmilkiib/pkgs/releases/download/${pkgname}-${pkgver}/${pkgname}-${pkgver}.tar.zst")
sha256sums=('e187706bad06bf84985a89dd9edf720920e2049d0eb82d52022579d3135af5a3')

export LC_ALL=C.UTF-8

package() {
  cd "${pkgname}-${pkgver}"

  install -dm755 "${pkgdir}/usr/share/midi/wikimedia-midi-files"
  cp -a files/. "${pkgdir}/usr/share/midi/wikimedia-midi-files/"

  install -Dm644 ATTRIBUTION.txt \
    "${pkgdir}/usr/share/licenses/${pkgname}/ATTRIBUTION.txt"
  install -Dm644 manifest.json \
    "${pkgdir}/usr/share/doc/${pkgname}/manifest.json"
}

# vim:set ts=2 sw=2 et:
