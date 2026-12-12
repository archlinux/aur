# Maintainer: ZilloweZ <zillowez@proton.me>

pkgname='zoi-bin'
_tag="Prod-Release-$pkgver"
pkgver=1.35.2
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

sha512sums_x86_64=('6806921169cdfda756ad6aba0e2ba83f0031d89fc7a97f2a97126a25d8e718dc1cdeda1d82b52cd4da33174fc8d1e772da9617bba49ae730a253c4da0da80337'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  'f8a4ec29d3c114c214f7b521825de687f29ef688239030fc6df45f19fb1d051cf95bd250e1a6fac05adc621b382e7acaf4c1ebe16587790b33e6579fa733c27c'
  '4f7e3c902ac922634e0c378db9f58cd248560511024fc81a07d4f8d5a97a847149b0e68ee649a783e61620046348cfff05642305f7cbf00c92be6b6e25f99620'
  '9f8d5a619d3215015b52c2214613c8901953817866145eed91b2aa1349a1da3fe2023deab32a5117b50a19a3098e70dbe1c5453a003fc596783a13f2d9aabd13')
sha512sums_aarch64=('1d3d94927f764392e5b308c0666c9a6d2bb0600473e0b14d82aafe822f3bbd072fdc5e45b03358b9218a586b0cb832c944be324d2c2532df44c71a50a584a0dd'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  'f8a4ec29d3c114c214f7b521825de687f29ef688239030fc6df45f19fb1d051cf95bd250e1a6fac05adc621b382e7acaf4c1ebe16587790b33e6579fa733c27c'
  '4f7e3c902ac922634e0c378db9f58cd248560511024fc81a07d4f8d5a97a847149b0e68ee649a783e61620046348cfff05642305f7cbf00c92be6b6e25f99620'
  '9f8d5a619d3215015b52c2214613c8901953817866145eed91b2aa1349a1da3fe2023deab32a5117b50a19a3098e70dbe1c5453a003fc596783a13f2d9aabd13')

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
