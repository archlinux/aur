# Maintainer: ZilloweZ <zillowez@proton.me>

pkgname='zoi-bin'
_tag="Prod-Release-$pkgver"
pkgver=1.32.0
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

sha512sums_x86_64=('0bc7064fe965f0a98432b4689698108a1cc7938da59adcb796bcdac103d217923b36fcabb5833dc2feb87216074e2ed498a8b6f7bdfb3736ab815b18c13c9122'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  'dc99b4bc121b246c3739d4155881baa692f96b57fc3ae10f5212466639964a04154226b4d2ece43595fb4f14d67b44251b633699156677db7b22e91789184970'
  '869970041a75470361699e36a94f6f5ba15db1b0af7160163f23b787bc8183d7f5104ebe5a5613d5b4e25220968e2d53a6fd933d4038ea8f862aa690342aaa8b'
  '119a954cf55df5ec59c2bbf861ca3dbcbac2253ce7bc3ac0b5ba9b289362e1e60cdef7a9b62e59214e1a7ce8dfede7203cdeafd4e64b2d6c2408a98ed72871c9')
sha512sums_aarch64=('161f23f90754b77bdda17893f734cfbe4cf5d7d3cab1dbaab4312a91de72c94ab9bf7ef2edce3ec2aab807a575ff65476dce1acfe1df2abe72fdc092255a6102'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  'dc99b4bc121b246c3739d4155881baa692f96b57fc3ae10f5212466639964a04154226b4d2ece43595fb4f14d67b44251b633699156677db7b22e91789184970'
  '869970041a75470361699e36a94f6f5ba15db1b0af7160163f23b787bc8183d7f5104ebe5a5613d5b4e25220968e2d53a6fd933d4038ea8f862aa690342aaa8b'
  '119a954cf55df5ec59c2bbf861ca3dbcbac2253ce7bc3ac0b5ba9b289362e1e60cdef7a9b62e59214e1a7ce8dfede7203cdeafd4e64b2d6c2408a98ed72871c9')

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
