# Maintainer: Francis Fajardo <fajardo@duck.com>

pkgname=ilspy-bin
pkgver=11.3.0.10298
_tag=v11.3
pkgrel=1
pkgdesc=".NET Decompiler with support for PDB generation, ReadyToRun, Metadata (&more)"
arch=('x86_64')
url="https://github.com/icsharpcode/ILSpy"
license=('MIT')
depends=('dotnet-runtime-10.0' 'fontconfig' 'libx11')
provides=('ilspy')
conflicts=('ilspy' 'ilspy-git')
options=('!strip' '!debug')
source_x86_64=("${url}/releases/download/${_tag}/ilspy_${pkgver}-1_amd64.deb")
sha256sums_x86_64=('53cd66f568baf0856cf94428af84370203f76dfbbc46fa8b5c7f34c175872a68')

package() {
    bsdtar -xf data.tar.* -C "$pkgdir/"
}
