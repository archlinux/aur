# Maintainer: Neal Peng<vimlinux@proton.me>

pkgname=govault
pkgver=0.10.3
pkgrel=1
pkgdesc="Native zero-CGO desktop client for Vaultwarden and Bitwarden-compatible servers"
arch=('x86_64')
url="https://github.com/txchen/govault"
license=('MIT')
depends=('glibc')
provides=('govault')
conflicts=('govault-bin')
options=('!strip')
source=(
  "govault-${pkgver}-linux-x64.pkg.tar.gz::${url}/releases/download/v${pkgver}/govault-${pkgver}-linux-x64.pkg.tar.gz"
  "govault-LICENSE::https://raw.githubusercontent.com/txchen/govault/v${pkgver}/LICENSE"
)
sha256sums=('c64241c61578700167ca1ecacaca6bc63ad999e0b9f43a854122d73cb5bbb186'
            '2404f97980441c6a8b7875d2806fcbdbac2d52d6813392a5a87eeba4d4a5ea28')
package() {
  bsdtar -xzf "govault-${pkgver}-linux-x64.pkg.tar.gz" -C "$pkgdir" opt usr
  install -Dm644 govault-LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
