# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=bliggity-bin
pkgver=0.2.0
pkgrel=1
pkgdesc="Terminal UI for Git that reads repositories in-process, written in Blood"
arch=('x86_64')
url="https://github.com/Den1zzDev/bliggity"
license=('GPL-2.0-only' 'MIT' 'LGPL-2.1-or-later' 'Unicode-3.0')
depends=('git')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!strip' '!debug')
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${url}/releases/download/v${pkgver}/bliggity-${pkgver}-linux-x86_64.tar.gz")
sha256sums_x86_64=('7afffe1ff609977e2471409753ac0f4a9188228183c57e9e339cc39c6e751ff4')

package() {
  cd "bliggity-${pkgver}-linux-${CARCH}"
  install -Dm755 bliggity -t "${pkgdir}/usr/bin"
  install -Dm644 bliggity.1 -t "${pkgdir}/usr/share/man/man1"
  install -Dm644 README.md CHANGELOG.md -t "${pkgdir}/usr/share/doc/${pkgname}"
  install -Dm644 LICENSE NOTICE ORIGINS.md THIRD_PARTY_LICENSES.md -t "${pkgdir}/usr/share/licenses/${pkgname}"
  local _f
  for _f in vendor/bit/LICENSE vendor/bit/THIRD-PARTY.md vendor/bit/licenses/*.txt vendor/bh/LICENSE vendor/ziggity/LICENSE; do
    install -Dm644 "${_f}" "${pkgdir}/usr/share/licenses/${pkgname}/${_f}"
  done
}
