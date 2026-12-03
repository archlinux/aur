# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=trout-bin
_pkgname=trout
pkgver=0.5.8
pkgrel=1
pkgdesc="mIRC-style terminal IRC client that can set up and run its own soju bouncer"
arch=('x86_64' 'aarch64')
url="https://github.com/maxrenaud/trout"
license=('MIT' 'AGPL-3.0-only')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${_pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/trout_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${_pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/trout_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('28f27590e44ec53d0dab62cf99311c2e927c447a574184eff8782eacafe41af8')
sha256sums_aarch64=('3f0014f24d03d91f9dc37acf522f8f322e2a3099c4ae3ff147886a2557526eb1')

package() {
  install -Dm755 trout -t "${pkgdir}/opt/${_pkgname}"
  local _dir
  for _dir in soju-linux-*; do
    install -Dm755 "${_dir}"/* -t "${pkgdir}/opt/${_pkgname}/${_dir}"
  done
  install -dm755 "${pkgdir}/usr/bin"
  ln -s "/opt/${_pkgname}/trout" "${pkgdir}/usr/bin/${_pkgname}"
  install -Dm644 README.md SOJU-SOURCE.md -t "${pkgdir}/usr/share/doc/${pkgname}"
  install -Dm644 LICENSE SOJU-LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
