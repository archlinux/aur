# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=codex-threadripper-bin
pkgver=0.3.6
pkgrel=1
pkgdesc="Keep Codex thread history aligned to one provider bucket"
arch=('x86_64' 'aarch64')
url="https://github.com/wangnov/codex-threadripper"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
_licrev=c2e2dbc2b201d4c0adcd461c8c0fd205bce82d15
source=("${pkgname}-LICENSE::https://raw.githubusercontent.com/wangnov/codex-threadripper/${_licrev}/LICENSE")
sha256sums=('b8db398275935e2550e420d1903527853a7b448d06f7f76f996716dfeeeda11a')
sha256sums_x86_64=('d55c31f3eb30b639c79242273edcc13abad10f0f3521914b6b04c12289121b80')
sha256sums_aarch64=('939b07412db895bbc4552a480b8aad5bf6def0a7af05359907545e45ccd22169')
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.xz::${_dl}/codex-threadripper-x86_64-unknown-linux-gnu.tar.xz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.xz::${_dl}/codex-threadripper-aarch64-unknown-linux-gnu.tar.xz")

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="codex-threadripper-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="codex-threadripper-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/codex-threadripper" "${pkgdir}/usr/bin/codex-threadripper"
  install -Dm644 "${pkgname}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
