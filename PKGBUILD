# Maintainer: Wasylq <wasylq@protonmail.com>
pkgname=apograph
pkgver=0.1.0
pkgrel=1
pkgdesc='Moves the curated part of a media library to another, renaming, carrying metadata and verifying on the way'
arch=('x86_64' 'aarch64')
url='https://github.com/Anastylosis/Apograph'
license=('GPL-3.0-only')
depends=('glibc')
makedepends=('go>=1.26')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/Anastylosis/Apograph/archive/v${pkgver}.tar.gz")
# The release workflow runs updpkgsums before publishing; SKIP lets makepkg
# parse the file locally.
sha256sums=('8b9fbe4ec70cd9c2274a13cfb5d008c5c82f71142864b43ca9859a4cf8cd0500')

build() {
  cd "Apograph-${pkgver}"
  export CGO_ENABLED=0
  go build -ldflags "-s -w -X main.version=v${pkgver} -X main.commit=aur -X main.date=$(date -u +%Y-%m-%dT%H:%M:%SZ)" -o apograph ./cmd/apograph
}

package() {
  cd "Apograph-${pkgver}"
  install -Dm755 apograph "${pkgdir}/usr/bin/apograph"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
