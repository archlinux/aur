# Maintainer: ZilloweZ <zillowez@proton.me>

pkgname='zoi-bin'
_tag="Prod-Release-$pkgver"
pkgver=1.35.9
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

sha512sums_x86_64=('eb9ce20836e5a3cad1f8f045e9481395ae6793e42bbc7ff75b16fc8ec8c25330c2b45113bacd690b3ab6187f2e53ac35d2d745b6f1cd14a85225879339ef80c8'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  'ecee336fe6a556067605e732dfe412353f7e5f9edebd6962fbfb7a2fad0e9e54806a1ba1c44493da69f5015d3f5feb055cb391c0649cedfce64a8c1061228d3a'
  '95ae7faf4f0c0547724489eebc0da6b7da3f1a49498e2ab345363dbef715eb0417e2105aeda4531fd2afde48aae49870fc9dfe51b06dc8bdd7abf5a2b66c1f72'
  'ab1323b4b1c0f53dd0fb47020407e4a7ef76809e71653261d395250f65e65c6b2cc822f7eabc8a233b10ee31e19287549869b56c96a89068a81f659cdfdc91f2')
sha512sums_aarch64=('4dfb61190117fc376051a9ca314eb6cfd9d6137c5b153bb22a8e72c5f6d2ddeca6d67ea82067ab229addfebb55fe97a60cf51dcbc69aa058f7dde448ec652c2c'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  'ecee336fe6a556067605e732dfe412353f7e5f9edebd6962fbfb7a2fad0e9e54806a1ba1c44493da69f5015d3f5feb055cb391c0649cedfce64a8c1061228d3a'
  '95ae7faf4f0c0547724489eebc0da6b7da3f1a49498e2ab345363dbef715eb0417e2105aeda4531fd2afde48aae49870fc9dfe51b06dc8bdd7abf5a2b66c1f72'
  'ab1323b4b1c0f53dd0fb47020407e4a7ef76809e71653261d395250f65e65c6b2cc822f7eabc8a233b10ee31e19287549869b56c96a89068a81f659cdfdc91f2')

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
