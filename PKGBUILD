# Maintainer: ZilloweZ <zillowez@proton.me>

pkgname='zoi-bin'
_tag="Prod-Release-$pkgver"
pkgver=1.29.44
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

sha512sums_x86_64=('b022f44458e6bf51b35ff46d8915d0ca87df51dab0ca38d5195e8ce7c78f6a738acafc3eea50542e45013554d154ee2f5903a84d4fae71ffaeaa14f220dad20f'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  'ace93f4fd0bf30e0f7e5796f5cc56c6f60c1b2fb546523ab67f5346b931175ddc4a7d2dec6f5af2f67a685dab6caea991976b6757eab7cd5f945113d4a70c32b'
  'c5c086ab56088244d24eb3ddc246fbae1c81d077b58f452a3df6e880420b27e45bb1d83bed3e86d6f09228c3de24aa85eb79694968bd1c4d6544796ace8203a7'
  '057530e6226bd16bdd36d90b577c06ea6800014bffd105f6d897e8e08535a589fdf872d8c5d4c5f824ae33719eed60c1e72dc441e9a12a31408beb732d3f1e35')
sha512sums_aarch64=('4f23618cb40c5b6f61451fb0de8b472f5a5286f987fbc7a33ee78560a00ddfdf7ba3dd78392584cd51321904c7e9663ac415572bf26c92ec08e0ee9ee76af2b9'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  'ace93f4fd0bf30e0f7e5796f5cc56c6f60c1b2fb546523ab67f5346b931175ddc4a7d2dec6f5af2f67a685dab6caea991976b6757eab7cd5f945113d4a70c32b'
  'c5c086ab56088244d24eb3ddc246fbae1c81d077b58f452a3df6e880420b27e45bb1d83bed3e86d6f09228c3de24aa85eb79694968bd1c4d6544796ace8203a7'
  '057530e6226bd16bdd36d90b577c06ea6800014bffd105f6d897e8e08535a589fdf872d8c5d4c5f824ae33719eed60c1e72dc441e9a12a31408beb732d3f1e35')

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
