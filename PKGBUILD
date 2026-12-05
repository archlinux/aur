# Maintainer: Robert Zhou <meep dot aur at meepzh dot com>
# Contributor: Julie Shapiro <jshapiro at nvidia dot com>

pkgname=p4
_version=2026.2
pkgver=2026.2.3151160
pkgrel=1

pkgdesc="Perforce's Helix command-line client"
arch=('x86_64')
depends=('glibc')
url="https://www.perforce.com"
license=('custom:p4')
options=('!debug')

_url="https://filehost.perforce.com/perforce"
_filename="${pkgname}-${pkgver}-${pkgrel}.tgz"

source=(LICENSE
        "${_filename}"::"${_url}/r${pkgver:2:4}/bin.linux26x86_64/helix-core-server.tgz")


b2sums=('17cc2778ca5c75b84b1dd210e5fdc06366e3019da86c9eb2039f285f807a4bf9dfeaa2d3d8040810e5eb0c8738caad1fa4af15985040b3e132f1d7f9a0fc0da6'
        'b748c7f25f9011586049aab6ccf65ca8db33747733004a7aef34685dd80e6588c5ed40030830c0968ff480355486bc34879616eec0dd7ba4b7a754dfa854696d')

# Perforce Software (Package Signing) <support+packaging@perforce.com>
validpgpkeys=('7123CB760FF18869'
              'E58131C0AEA7B082C6DC4C937123CB760FF18869')

package() {
  install -D -m 644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/license.txt"
  install -D -m 755 "${pkgname}" "${pkgdir}/usr/bin/${pkgname}"
}

# vim:set ts=2 sw=2 et:
