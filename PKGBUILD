# Maintainer: ZilloweZ <zillowez@proton.me>

pkgname='zoi-bin'
_tag="Prod-Release-$pkgver"
pkgver=1.29.36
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

sha512sums_x86_64=('06604ef0976b244f50a0f499bbe8356c83bba9ea2b3c57b8fe8d1d8e8dcc33c35dd6e620a079229d9a8ae45e93d70865dcf18d9bed1cf7b1f31636a7495ecbbc'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  '658d679e34c701c85ca1f3256dd062c19b518f17e3819fd3ef18d3784f6f67dd2a3b4f23e3e1281f763861a6aa9119a0702e81c24d4ac81c57d65094974f596c'
  '5377346a4814b36731946047d31cda7bc6c989633460853b8a93c4341a66e1fc8cc9123e0c9df94a6a2e683879abd9251fdbdb7a885e14666bf1cafe831b7eb8'
  '2fb2f0666ac413b03b6e10bbc20dc3fbf49b78b0c3df4c541b939e3408c832bf63cc927e227caa6a980e51f9e6a55a79b54b5b1403202a2ce4cd01d26d7154ff')
sha512sums_aarch64=('14aad99b1e723118f1802b2c3fc6d317e747699803a43cde60b1f01c057dfab1d56a41ec8387d3898229111247ea2219df27420bcf56cf0bfbf9c24398214fdd'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  '658d679e34c701c85ca1f3256dd062c19b518f17e3819fd3ef18d3784f6f67dd2a3b4f23e3e1281f763861a6aa9119a0702e81c24d4ac81c57d65094974f596c'
  '5377346a4814b36731946047d31cda7bc6c989633460853b8a93c4341a66e1fc8cc9123e0c9df94a6a2e683879abd9251fdbdb7a885e14666bf1cafe831b7eb8'
  '2fb2f0666ac413b03b6e10bbc20dc3fbf49b78b0c3df4c541b939e3408c832bf63cc927e227caa6a980e51f9e6a55a79b54b5b1403202a2ce4cd01d26d7154ff')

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
