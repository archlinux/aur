# Maintainer: ZilloweZ <zillowez@proton.me>

pkgname='zoi-bin'
_tag="Prod-Release-$pkgver"
pkgver=1.29.28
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

sha512sums_x86_64=('1f10400bd049dd16bf3026f59fff0492943ce09bb11634eeb95f1d6533a7bf82e56ee0bdea59cd5b504a8fcbb26ba8cff7502688a9f319bfae87069d5c31cc43'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  'ac260c7ea4f1276085819de23edf61c06c1fbb6a244375bd0fe349d0c9d4dfcd4ee6e50f28900f1c73aeb8645d38c0aa9271427d90ab9c5582b66f25db7d108b'
  'eda8ae416b402f539002062d601834da18b3bf8a1816338edab975e66a0365b052e55a9ff8f77994835ae038e2f9cb35b491267bb2856fc7c3542be71653a42c'
  '5a6e99fa9baa3f4f97bd2b1eb4022398f16b177fe4bf8aa289f935019e876a40e91fe3a293c52e93e2656967095715f92f006f77c19b5ec216a021f0f38f2c71')
sha512sums_aarch64=('dc3fe25dbab0794901f67e358517d121f7467738b667fde6c7f598cdafb166972af94a69ecc6c010049a2d6ab2239cce31d920dc70bb64bda91aca33d0e51f14'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  'ac260c7ea4f1276085819de23edf61c06c1fbb6a244375bd0fe349d0c9d4dfcd4ee6e50f28900f1c73aeb8645d38c0aa9271427d90ab9c5582b66f25db7d108b'
  'eda8ae416b402f539002062d601834da18b3bf8a1816338edab975e66a0365b052e55a9ff8f77994835ae038e2f9cb35b491267bb2856fc7c3542be71653a42c'
  '5a6e99fa9baa3f4f97bd2b1eb4022398f16b177fe4bf8aa289f935019e876a40e91fe3a293c52e93e2656967095715f92f006f77c19b5ec216a021f0f38f2c71')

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
