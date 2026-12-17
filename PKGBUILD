# Maintainer: ZilloweZ <zillowez@proton.me>

pkgname='zoi-bin'
_tag="Prod-Release-$pkgver"
pkgver=1.36.0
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

sha512sums_x86_64=('7f909dde273c32272ee7e7dd67d7313ab29affabb84d1826b2ce45d74794dac9092240641da4b6b792b3542c165467b18cd76f3df44f1c9fba0f4b759048a64d'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  'de0e87b41d689d9b9fba4c8aaa7bd9a237f3d5faeb9713a1cb2499d34890dc64bed31e3b3a16457a758c926c0e26cdb20e9617a1c3aa826a792644a2c12e969b'
  '37e93aca9ad8340dafe7e8c9c840d941f1c6c69ad1cc8fae916bf020ea7783389740d84e7e5b0420e2a2b6c69b4a16ad6ef103b6f20145b0ede1e5b7f06f60c2'
  'fa1b49c6e3aff79a22a0b63adcf89dc3cb7f28883dadd44f724db77eef84eb642d72ce2c664f56579f40fbfea6ef9b6ae2605d0955cb3cdcee0af6ae1375e419')
sha512sums_aarch64=('1347aeaaf679a4d43d78c8d31cdd4adebb47d6f77fe71de4454d3c3c7bc7ad2788435990a0f133b0768faece438e71336a0dbe9595970d412bb7593d94be765e'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  'de0e87b41d689d9b9fba4c8aaa7bd9a237f3d5faeb9713a1cb2499d34890dc64bed31e3b3a16457a758c926c0e26cdb20e9617a1c3aa826a792644a2c12e969b'
  '37e93aca9ad8340dafe7e8c9c840d941f1c6c69ad1cc8fae916bf020ea7783389740d84e7e5b0420e2a2b6c69b4a16ad6ef103b6f20145b0ede1e5b7f06f60c2'
  'fa1b49c6e3aff79a22a0b63adcf89dc3cb7f28883dadd44f724db77eef84eb642d72ce2c664f56579f40fbfea6ef9b6ae2605d0955cb3cdcee0af6ae1375e419')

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
