# Maintainer: ZilloweZ <zillowez@proton.me>

pkgname='zoi-bin'
_tag="Prod-Release-$pkgver"
pkgver=1.37.0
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

sha512sums_x86_64=('395f06d77e709e6e416fb1e87c3a0b979ca48b9b3aee603394bec679b3f2a94cc785bd2e2568e895a4212afc6d13a93527b0ac4c03e4e1cc519e7eeb2cfcad99'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  'f4cce7b6f4b8c7b3551f435cfbeaa2750bb2f0194b64f7c7385adebaf375e655578bed4b675c2c2f14ea0742407e7896fa935dc4006378a0205b8964fa76b833'
  'af8d4bdee64cf2b96213877f88ad9bcaedd4eb6d90eda13588700ee44b3112d3474b92940d71e38fc33de25e200effb9a1be2e9dee8d8e31019b452e734d851d'
  '35232aa5a20c2472ea6000392162f70883cda523e759a5a52302044b9895a3467189fe2c6f8939669a27378b863dcf219e5b21294204da460aff4a1bbfbc773b')
sha512sums_aarch64=('9ba517636599df2679793737e5751c48728aafea7be3a50172afac0d7225ad837b19964f3affeee45d59cf103043bd74a209afc7ebb4eaff163bb80f2526a531'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  'f4cce7b6f4b8c7b3551f435cfbeaa2750bb2f0194b64f7c7385adebaf375e655578bed4b675c2c2f14ea0742407e7896fa935dc4006378a0205b8964fa76b833'
  'af8d4bdee64cf2b96213877f88ad9bcaedd4eb6d90eda13588700ee44b3112d3474b92940d71e38fc33de25e200effb9a1be2e9dee8d8e31019b452e734d851d'
  '35232aa5a20c2472ea6000392162f70883cda523e759a5a52302044b9895a3467189fe2c6f8939669a27378b863dcf219e5b21294204da460aff4a1bbfbc773b')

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
