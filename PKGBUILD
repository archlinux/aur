# Maintainer: ZilloweZ <zillowez@proton.me>

pkgname='zoi-bin'
_tag="Prod-Release-$pkgver"
pkgver=1.35.6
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

sha512sums_x86_64=('848a2c660a65aa53aa0a6baafd6c3e340300d1eaadef3e27b0f8278ea89b1ee5db95fa42d31a8893ed820afabbc90f36b7aede552914d685dffed8d301ba2a98'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  'c06810b2d09191d236b422fadd318c4affed3f939e3ca1b119de4625139ed40fdafda40ae410045b7adc4b6c7a3c2ddd070e51946536b6dabe3d638535f2bbb0'
  '05ef616494332291c2ce81905dc1b5e0f3d4a4c711fc3fc297ed91a8039ddb57a82f677abc930ead8f08bea10980e91cc758f7d6e704f676c4e4a724da06e635'
  'ac2bfa9b1e9d1b4f0b1e9937947c3d4d791773000307324e240f37d95d2226013174e5d370f1114a17a915e0962c55b47dec267271e3e7f1cd0b8ac01a6bd5a1')
sha512sums_aarch64=('4ca4722ea6ad170ae4d464720dd504793b68c7c83291c4cfbf7e10aedac16826164d86c92c161cef978a8253eb2709d1e5b5e988d0bce125babf3b63978d859b'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  'c06810b2d09191d236b422fadd318c4affed3f939e3ca1b119de4625139ed40fdafda40ae410045b7adc4b6c7a3c2ddd070e51946536b6dabe3d638535f2bbb0'
  '05ef616494332291c2ce81905dc1b5e0f3d4a4c711fc3fc297ed91a8039ddb57a82f677abc930ead8f08bea10980e91cc758f7d6e704f676c4e4a724da06e635'
  'ac2bfa9b1e9d1b4f0b1e9937947c3d4d791773000307324e240f37d95d2226013174e5d370f1114a17a915e0962c55b47dec267271e3e7f1cd0b8ac01a6bd5a1')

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
