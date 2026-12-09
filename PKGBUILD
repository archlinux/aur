# Maintainer: ZilloweZ <zillowez@proton.me>

pkgname='zoi-bin'
_tag="Prod-Release-$pkgver"
pkgver=1.33.0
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

sha512sums_x86_64=('c02be8f08f0ad612627b5e435641dbc97617cb1f388a23b648bd927f7f0816725e22aff5da30ee6900ab81d46fcd827c69655b2f80ea9bd42fccce5d4a5df83f'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  '96f6d582a81d7dcb5b45386f05bce098dc3cb28b7b53f4422a361cf12de44f4119f6c7e9c58d5a0b46b9615ae047759023651fe64134c6cd1ef552c85b02031e'
  '62275e6ed6c71b2a88f4261733f720b8ab00140f5088938f809791dd0cb9ebdddb7c4d7e81b5c30ab662491772591bf45f0f534655491d31fbcd94c16e003206'
  '7b9db977d1b94ec83323def04bf5aa80ef8c1ab36062515434f3f713196a233776c4e766dc4b7dd52481c28a8d9fac68c3abcb72dd80c8b5f23e1eac00b5c700')
sha512sums_aarch64=('fec889cb89795878d552ad2595d95d3d640e6eddaeb1799d53bea6db9b032ed6aac2ec202dfc53d9e387ed02bd380a515b9b5abb0b9ab31e0a82d3f200fd354c'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  '96f6d582a81d7dcb5b45386f05bce098dc3cb28b7b53f4422a361cf12de44f4119f6c7e9c58d5a0b46b9615ae047759023651fe64134c6cd1ef552c85b02031e'
  '62275e6ed6c71b2a88f4261733f720b8ab00140f5088938f809791dd0cb9ebdddb7c4d7e81b5c30ab662491772591bf45f0f534655491d31fbcd94c16e003206'
  '7b9db977d1b94ec83323def04bf5aa80ef8c1ab36062515434f3f713196a233776c4e766dc4b7dd52481c28a8d9fac68c3abcb72dd80c8b5f23e1eac00b5c700')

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
