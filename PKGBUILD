# Maintainer: ZilloweZ <zillowez@proton.me>

pkgname='zoi-bin'
_tag="Prod-Release-$pkgver"
pkgver=1.35.7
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

sha512sums_x86_64=('a7ed291a9e8bdbdadb86d9b3669b68ce21e32d694fafe1f8c1b54132fbf0d7e6c7445bb54a94b1943d9d7ac67f17d87bb3e35df575bb7a617bab68f370bf3bc0'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  '32aee8f4eee6e5c6862cdac03780e7cc56e5df1cce3befe721f6f81d5119e7a913f448348519a914f6cc578ec8fa4c8b2c1a65000752f3a5dcb9762190365c22'
  'cc9171f1f43a40347af6d3aa1cb5a76b6a782f6abd06ac1cd439256a096e23bf9682c12a5d8a61f2b7ae6c50d93cf1d492f28a6d40a26e7234d738d661d101a1'
  '23f103402749fc8221e00b1ac820059dd7704667e26778b1a24689567fc66b7be809f3656efa2bc2cd54f3a67ffd074e3427b2b360851ea8f8dc2ca5c8e1f2ef')
sha512sums_aarch64=('49ada5f821e5e23d74d551a3622e978bc80ec9c2ebf84f373120727211b0aab103864080a947d8e34f4a87169480f0ce28223933529075d1008803cef38dc5d9'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  '32aee8f4eee6e5c6862cdac03780e7cc56e5df1cce3befe721f6f81d5119e7a913f448348519a914f6cc578ec8fa4c8b2c1a65000752f3a5dcb9762190365c22'
  'cc9171f1f43a40347af6d3aa1cb5a76b6a782f6abd06ac1cd439256a096e23bf9682c12a5d8a61f2b7ae6c50d93cf1d492f28a6d40a26e7234d738d661d101a1'
  '23f103402749fc8221e00b1ac820059dd7704667e26778b1a24689567fc66b7be809f3656efa2bc2cd54f3a67ffd074e3427b2b360851ea8f8dc2ca5c8e1f2ef')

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
