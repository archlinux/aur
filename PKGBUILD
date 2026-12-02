# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=declutter-diff-bin
pkgver=0.2.1
pkgrel=1
pkgdesc="A diff viewer for reviewing AI-written code that hides comments, tests, imports, logging"
arch=('x86_64' 'aarch64')
url="https://github.com/NikolajMosbaek/declutter-diff"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.xz::${_dl}/declutter-diff-x86_64-unknown-linux-gnu.tar.xz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.xz::${_dl}/declutter-diff-aarch64-unknown-linux-gnu.tar.xz")
sha256sums_x86_64=('9d5eeea09e0b77c27c72a30c6a727add927f23f704f4fc1d31fac704a4a6dd59')
sha256sums_aarch64=('a7c274e82d5ecbbf59b2e05e5f2610b4d6c036fe5c0811b094550013ee451613')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="declutter-diff-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="declutter-diff-aarch64-unknown-linux-gnu" ;;
  esac
  cd "$_dir"
  install -Dm755 "declutter" "${pkgdir}/usr/bin/declutter"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}
