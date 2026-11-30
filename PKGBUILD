# Maintainer: ZilloweZ <zillowez@proton.me>

pkgname='zoi-bin'
_tag="Prod-Release-$pkgver"
pkgver=1.29.29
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

sha512sums_x86_64=('3fefb3c567f97963e8bd21eff26b79de734cabe3822b08520e1ffb0aa7185438bbfce6042bc4dde800e920a1ee7130dd2f9dc67489d84226ae96d79b9efc85c7'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  'ee47e544ea30bbba34af759590f2af43b8eb3a8692b79818fa660043e10b655adb4a82b132d29991380e940852653d400a288b3130855daa3b0dfef214c56109'
  '6f3d874428c0558c019b81a48d73efa4a3f1c855ba55f3584b68cfebf64b34819c69891eef8310f390de73583a8aed69613f1db1cdb16bfb08b692d44c2461b4'
  '14acb1a1fd3bf2e1922ab0b6cf80ecaff91842fa8d948292f500865828b63c1471a83b16740f294e3c23636c9ded4c3944f2489029e91a4c2f06c8427f400177')
sha512sums_aarch64=('919ef9fd85845043f7f06555e024ac6146932802bee7fecfe91333dd80db07316937f0c428ca01b6e1bfe6753b10f94813cdad295ccc2e65efbfada45cfb154d'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  'ee47e544ea30bbba34af759590f2af43b8eb3a8692b79818fa660043e10b655adb4a82b132d29991380e940852653d400a288b3130855daa3b0dfef214c56109'
  '6f3d874428c0558c019b81a48d73efa4a3f1c855ba55f3584b68cfebf64b34819c69891eef8310f390de73583a8aed69613f1db1cdb16bfb08b692d44c2461b4'
  '14acb1a1fd3bf2e1922ab0b6cf80ecaff91842fa8d948292f500865828b63c1471a83b16740f294e3c23636c9ded4c3944f2489029e91a4c2f06c8427f400177')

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
