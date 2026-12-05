# Maintainer: ZilloweZ <zillowez@proton.me>

pkgname='zoi-bin'
_tag="Prod-Release-$pkgver"
pkgver=1.29.41
pkgrel=1
pkgdesc="Advanced Package Manager & Environment Orchestrator (pre-compiled binary)"
arch=('x86_64' 'aarch64')
url="https://gitlab.com/zillowe/zillwen/zusty/zoi"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
depends=('git' 'gnupg')
optdepends=(
  'bash-completion: for bash shell completion'
  'zsh: for zsh shell completion'
  'fish: for fish shell completion'
  'bubblewrap: for running contained apps'
)
_downloads="$url/-/releases/Prod-Release-$pkgver/downloads"

source_x86_64=("${pkgname%-bin}-linux-amd64.tar.zst::$_downloads/${pkgname%-bin}-linux-amd64.tar.zst"
  "LICENSE::$_downloads/LICENSE"
  "zoi.1::$_downloads/zoi.1"
  "zoi-rs.3::$_downloads/zoi-rs.3"
  "zoi-lua.5::$_downloads/zoi-lua.5")
source_aarch64=("${pkgname%-bin}-linux-arm64.tar.zst::$_downloads/${pkgname%-bin}-linux-arm64.tar.zst"
  "LICENSE::$_downloads/LICENSE"
  "zoi.1::$_downloads/zoi.1"
  "zoi-rs.3::$_downloads/zoi-rs.3"
  "zoi-lua.5::$_downloads/zoi-lua.5")

sha512sums_x86_64=('5a055389071850f53cee2ed9cecf1018f9603735edcd2ba0fe0a9a37eae8415de8e0f828d2816c8dc2498e24d3069826dc30205e1debdabc8960682ab4f46ad3'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  '1acc671b77871a7e575e68783930ec0580e172b5d6b4e1712b513389f515a578bab5f7dd82bd711687c120c683377e494b2df117eb0a710ef2e1a5fbed7c0743'
  '7cc727f90c90c5ada8ace27c49ce96c22b1be882cd4f1884fb96f2e4aae917f0b187a4da84dfdf34c3ea51597d2d98f8c4c13a5dcf9d01a6f1524329257b6bad'
  'f10d37389bd8e792f5fde730e1ca22daf827248cab1116bc11754abd58c45e74b3c8552f759485607a34f9a885f598129338a04af49fd7b6d6aadd771053c364')
sha512sums_aarch64=('e7213f80db842715c2c924a3f73c1b278f307a68d658e980390d6cdc6ea87999351be9fafcd28cd69498a2d4d0edb0d923dcefe1ed31d97f34817f434a3107d7'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  '1acc671b77871a7e575e68783930ec0580e172b5d6b4e1712b513389f515a578bab5f7dd82bd711687c120c683377e494b2df117eb0a710ef2e1a5fbed7c0743'
  '7cc727f90c90c5ada8ace27c49ce96c22b1be882cd4f1884fb96f2e4aae917f0b187a4da84dfdf34c3ea51597d2d98f8c4c13a5dcf9d01a6f1524329257b6bad'
  'f10d37389bd8e792f5fde730e1ca22daf827248cab1116bc11754abd58c45e74b3c8552f759485607a34f9a885f598129338a04af49fd7b6d6aadd771053c364')

package() {
  install -Dm755 "${srcdir}/${pkgname%-bin}" "$pkgdir/usr/bin/${pkgname%-bin}"

  install -Dm644 "${srcdir}/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

  local _bash_completion_dir="$pkgdir/usr/share/bash-completion/completions"
  install -d "$_bash_completion_dir"
  "$pkgdir/usr/bin/${pkgname%-bin}" generate-completions bash >"$_bash_completion_dir/${pkgname%-bin}"

  local _zsh_completion_dir="$pkgdir/usr/share/zsh/site-functions"
  install -d "$_zsh_completion_dir"
  "$pkgdir/usr/bin/${pkgname%-bin}" generate-completions zsh >"$_zsh_completion_dir/_${pkgname%-bin}"

  local _fish_completion_dir="$pkgdir/usr/share/fish/vendor_completions.d"
  install -d "$_fish_completion_dir"
  "$pkgdir/usr/bin/${pkgname%-bin}" generate-completions fish >"$_fish_completion_dir/${pkgname%-bin}.fish"

  install -Dm644 "${srcdir}/zoi.1" "$pkgdir/usr/share/man/man1/zoi.1"
  install -Dm644 "${srcdir}/zoi-rs.3" "$pkgdir/usr/share/man/man3/zoi-rs.3"
  install -Dm644 "${srcdir}/zoi-lua.5" "$pkgdir/usr/share/man/man5/zoi-lua.5"
}
