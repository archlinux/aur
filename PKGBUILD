# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=cpu-cli-bin
pkgver=2.0.0
pkgrel=1
pkgdesc="Show CPU model, cores, caches and features, like a modern lscpu"
arch=('x86_64' 'aarch64')
url="https://github.com/priyansh-anand/cpu-cli"
license=('GPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.xz::${_dl}/cpu-cli-x86_64-unknown-linux-musl.tar.xz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.xz::${_dl}/cpu-cli-aarch64-unknown-linux-musl.tar.xz")
sha256sums_x86_64=('a337eb8697da9b327748a52af5d20b9ef37e0112056cd13935bc21ead1d63230')
sha256sums_aarch64=('f91d48f11fe43add2bc4074616a237812dded970c1a3335261a10bcd91481aac')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="cpu-cli-x86_64-unknown-linux-musl" ;;
    aarch64) _dir="cpu-cli-aarch64-unknown-linux-musl" ;;
  esac
  install -Dm755 "${_dir}/cpu" "${pkgdir}/usr/bin/cpu"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
