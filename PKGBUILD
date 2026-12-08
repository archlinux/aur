# Maintainer: ZilloweZ <zillowez@proton.me>

pkgname='zoi-bin'
_tag="Prod-Release-$pkgver"
pkgver=1.31.0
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

sha512sums_x86_64=('0e27ac77030db1b8ee81d0922bb8ec15423e22d697f2964f85f2d1153768470b508e7568d4223232df8f34bc6f321acdf1ebfae0d2a3d75873c35cd4ac642a4a'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  '1c0034a9fca848e94dfaddc5ec0f48f00452bd88b74d8e2f120e8f038c616e61ceedb35fa3dd5cadd17c25e88de2e77ca21ab81cd604259771c8654de15cfa5b'
  '28ad9bceda57ce9bdd7f567ff8c5454bac8989cfa535fc243659e0dd9e69a4916a2085f5991b4f70d4e240ae06b772f3a50d7a2dcdb8264279b0344d1ef0c502'
  '17ecb6d618999756109c472cfa9eb15b854cf1e619683414ed653a78c171b5a9e03ce4bbdc50c9fdfb0d7a8531c26701cdb42fe7e5da9ddd283baa18f9008629')
sha512sums_aarch64=('a3285b27e39e2302d4dc2087a2ade9ed555d407064161ccdb8071c737a204fd0abfaa23d84bd6717d5f3ab5149347d305f8592ddf579c91a72a50fbcfde11fc7'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  '1c0034a9fca848e94dfaddc5ec0f48f00452bd88b74d8e2f120e8f038c616e61ceedb35fa3dd5cadd17c25e88de2e77ca21ab81cd604259771c8654de15cfa5b'
  '28ad9bceda57ce9bdd7f567ff8c5454bac8989cfa535fc243659e0dd9e69a4916a2085f5991b4f70d4e240ae06b772f3a50d7a2dcdb8264279b0344d1ef0c502'
  '17ecb6d618999756109c472cfa9eb15b854cf1e619683414ed653a78c171b5a9e03ce4bbdc50c9fdfb0d7a8531c26701cdb42fe7e5da9ddd283baa18f9008629')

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
