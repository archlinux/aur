# Maintainer: Oliver Schantz (frequency403)

pkgname=license-me-cli-bin
pkgver=0.9.0 # x-release-please-version
pkgrel=1
pkgdesc="Finds Git repositories without license or README and adds both (command line, release build)"
arch=('x86_64')
url="https://frequency403.github.io/LicenseMe/"
license=('MIT')
depends=('gcc-libs' 'glibc' 'icu' 'openssl')
provides=("license-me-cli=${pkgver}")
conflicts=('license-me-cli')
# The .NET application is attached to the executable. Stripping would remove it.
options=('!strip' '!debug')

source=("license-me-${pkgver}.tar.gz::https://github.com/frequency403/LicenseMe/releases/download/v${pkgver}/license-me-linux-x64.tar.gz")
sha256sums=('e151aaa568cc7dc118aa68ccc8846b5a032e4eda8ac571e989d47af76c01532d')

package() {
  install -Dm755 license-me "${pkgdir}/usr/bin/license-me"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
