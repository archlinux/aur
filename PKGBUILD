# Maintainer: ZilloweZ <zillowez@proton.me>

pkgname='zoi-bin'
_tag="Prod-Release-$pkgver"
pkgver=1.29.27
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

sha512sums_x86_64=('fdf6a936d81c7722f674f5b3bc749d46527818d4bf3613a3eaeacd7ead665efbcd4cb89a755f44813c0be1fdecabc469554d370277fc70f16183a51efb798fb3'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  '452a01af9551fcd434c048c0213dc5469b7b2b6f9638ec734e1e12dbe02f43a1bdfc0178405ad8e4914c4b9ce1f3569f001822f1c6ebfd1bbfb29672a99e0400'
  'e3571dcb48c9bf123cd889df21ff28c950f67436f6f139bb6f72a90e63cc9fd8344566643fd64af136b25871d1e170b5802754033ca4248281028152f07649bf'
  'ae2db49c1d9ce7d417d05d5513ed7a3eefc3872ea7b5fb4aed6cee4a69ca2c6521262c604c716f53092569e27820bd294a7df4e55b33675b141fb24417caae41')
sha512sums_aarch64=('3c5ebfb7e458e40aec4f78c497cb026e6611e5f566ad2daa3f0748300fd70670d075acb147824bb056f5c5583753184e445ba4659f0dc9006aed619edf48bae3'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  '452a01af9551fcd434c048c0213dc5469b7b2b6f9638ec734e1e12dbe02f43a1bdfc0178405ad8e4914c4b9ce1f3569f001822f1c6ebfd1bbfb29672a99e0400'
  'e3571dcb48c9bf123cd889df21ff28c950f67436f6f139bb6f72a90e63cc9fd8344566643fd64af136b25871d1e170b5802754033ca4248281028152f07649bf'
  'ae2db49c1d9ce7d417d05d5513ed7a3eefc3872ea7b5fb4aed6cee4a69ca2c6521262c604c716f53092569e27820bd294a7df4e55b33675b141fb24417caae41')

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
