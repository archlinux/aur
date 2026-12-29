# Maintainer: ZilloweZ <zillowez@proton.me>

pkgname='zoi-bin'
_tag="Prod-Release-$pkgver"
pkgver=1.43.0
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

sha512sums_x86_64=('d707f76cd463dd2ef5dfda02744213adc4ab0a115ebb5e3dce5b54646d4a0ae9b0188438ce4d2df3a0f224bf2c70033159c78b63adb3b9e43fdfa3d235c737d3'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  '1d8d1c3a1072002b5725960d57d87bded79fde5cee170097cb969bf5f66d745c26944b8c5199af673819ec855bd4534a87d9c99ef20958fa8a8b552df0151284'
  '1db48a371e19c2044e7c5a3553a5e63cbf45dbb1d240ecee5e7adb03210bd76a5948ef4308931311d9ab5eb20bb25ceea2fbeeecb1ab68756eb2ece4874bc8b7'
  'dce134616326da86fdb1d40389199baf9969827d5e169491928a78e7cc1d64e04921cb06e109c87eb2ed0afe8a9b6abbb0ac82fa392e17db0d577a3848be1252')
sha512sums_aarch64=('5a8a8e4e6e8dbe70e6afe1562f1e23f3e924e5e07991a6a666de3032e83aff08d642fdb1eccbea46cdd04fe2441d3be19b932aa24f9d1666a5d8fb2a606a688d'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  '1d8d1c3a1072002b5725960d57d87bded79fde5cee170097cb969bf5f66d745c26944b8c5199af673819ec855bd4534a87d9c99ef20958fa8a8b552df0151284'
  '1db48a371e19c2044e7c5a3553a5e63cbf45dbb1d240ecee5e7adb03210bd76a5948ef4308931311d9ab5eb20bb25ceea2fbeeecb1ab68756eb2ece4874bc8b7'
  'dce134616326da86fdb1d40389199baf9969827d5e169491928a78e7cc1d64e04921cb06e109c87eb2ed0afe8a9b6abbb0ac82fa392e17db0d577a3848be1252')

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
