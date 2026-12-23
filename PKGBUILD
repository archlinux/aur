# Maintainer: ZilloweZ <zillowez@proton.me>

pkgname='zoi-bin'
_tag="Prod-Release-$pkgver"
pkgver=1.39.0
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

sha512sums_x86_64=('2ff2033068f5606f4329513dc4c6254a40f52ef1316c0c51fba830be2f83fd78a4f02dc28a46d3e4f61547d8e870de528a3c62c9ca68dd3b0fcff2173e03aafe'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  '0eea82b87cc23a6f34db8cb06663b455d7e6bd369c2cef7c0cd03d122a9c19ae406df9f23ba5ae885ee801121d8e279340d9115012b818cc08c0298f1833922c'
  '1b474e23376eb3f80881b06c91dfff00f6534fd6d9d2b4957736910cc2e276a6439dddc7a168865fc0febbb18f290b0a9bdb5a1412fb35e05227cb550ac5cc25'
  '60071869abc5cfdffbf546cebcdd82d64f3ce938c3976a90142051ecfd5f1a4483ed7882f794f9eb6ecb78171204e5825583e5673b30fd8e2761c35e1c0b33b2')
sha512sums_aarch64=('166a58d40cec7b8478b1b597061ff3be6e878998f510c3805cbfcf7da8d8a932fc6276ff9f66d4b926465e3faaf0370a6f649ce80c6a8bc4cd3ccc1b231672b6'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  '0eea82b87cc23a6f34db8cb06663b455d7e6bd369c2cef7c0cd03d122a9c19ae406df9f23ba5ae885ee801121d8e279340d9115012b818cc08c0298f1833922c'
  '1b474e23376eb3f80881b06c91dfff00f6534fd6d9d2b4957736910cc2e276a6439dddc7a168865fc0febbb18f290b0a9bdb5a1412fb35e05227cb550ac5cc25'
  '60071869abc5cfdffbf546cebcdd82d64f3ce938c3976a90142051ecfd5f1a4483ed7882f794f9eb6ecb78171204e5825583e5673b30fd8e2761c35e1c0b33b2')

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
