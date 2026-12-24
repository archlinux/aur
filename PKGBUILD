# Maintainer: agony <27015 at riseup dot net>

pkgname=evernote2md-bin
pkgver=0.23.2
pkgrel=1
pkgdesc='Convert Evernote .enex export files to Markdown (prebuilt)'
arch=('x86_64' 'aarch64')
url='https://github.com/wormi4ok/evernote2md'
license=('MIT')
provides=("evernote2md=${pkgver}")
conflicts=('evernote2md')
_release="${url}/releases/download/v${pkgver}"
source=("evernote2md-${pkgver}-LICENCE::https://raw.githubusercontent.com/wormi4ok/evernote2md/v${pkgver}/LICENCE")
source_x86_64=("${_release}/evernote2md_${pkgver}_Linux_amd64.tar.gz")
source_aarch64=("${_release}/evernote2md_${pkgver}_Linux_arm64.tar.gz")
sha256sums=('a32aff4094dbc9bc1eb15452b5312032f28490e3a0ed1310f199583b80ebfbc0')
sha256sums_x86_64=('a9a0f8f0f9936a9eed123830b7bfe7ce36d7698e62ba7365025d8143e0288b1e')
sha256sums_aarch64=('2d276b20baf59592c3bc9001775b999c03fc90de07a9ba1f8b88e19286874ac1')

package() {
  install -Dm755 evernote2md -t "${pkgdir}/usr/bin"
  install -Dm644 "evernote2md-${pkgver}-LICENCE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENCE"
}
