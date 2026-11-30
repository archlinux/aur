# Maintainer: szdytom <szdytom@users.noreply.github.com>
# LocalSend CLI - https://localsend.org/

pkgname=localsend-cli-bin
pkgver=1.19.0
pkgrel=1
pkgdesc="An open-source cross-platform alternative to AirDrop (CLI version)"
arch=('x86_64' 'aarch64')
url="https://github.com/localsend/localsend"
license=('AGPL-3.0-only')
depends=('glibc' 'libgcc')

source_x86_64=("https://github.com/localsend/localsend/releases/download/v${pkgver}/LocalSend-CLI-${pkgver}-linux-x86-64.tar.gz")
source_aarch64=("https://github.com/localsend/localsend/releases/download/v${pkgver}/LocalSend-CLI-${pkgver}-linux-arm-64.tar.gz")
sha256sums_x86_64=('9076909a259288ae6458a04a4e032f4b6b0c9073cb446a106448aa393fe5f5a2')
sha256sums_aarch64=('e92f955a17c5c5233c9bbeb8701c50da4033c8f239ee3c3e77fe74d7d33265b0')

build() {
  :
}

package() {
  install -Dm755 "$srcdir/localsend-cli" -t "$pkgdir/usr/bin"
}
