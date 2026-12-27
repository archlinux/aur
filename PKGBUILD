# Maintainer: ZilloweZ <zillowez@proton.me>

pkgname='zoi-bin'
_tag="Prod-Release-$pkgver"
pkgver=1.40.1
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

sha512sums_x86_64=('96c69a02a975cb08a12280e400b6a9f3b48b1cc085f6ba334787252aa1903dc5e32615a55d551d44cc19104efca2d8ea8c0abaf537613a8b8b4fd1999201ca66'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  '0bbc34ae7299f5a681de75637df9b9d23f327bd267c1345336911aa97bc7c2bdf564a2532f47f25842b92b8cb9cecf20466aa160967b656aaa8b8ae61d9e07c5'
  '75ae3210ab089f58f7a76232df0655ef8e3ecc838dcce1f6c81ca608077b67d53edf45cc19f1d6a17e08ea4b11b92ae6fd5317853db99ba6151f4581e6d48383'
  '2898eabc970605522108d260364695d8dc7027508901eca4dda735aca9e8daacea86e73c7c85b1acdd1a5343c4bc055837d0db131afc9ec0a6b51316f31ce06c')
sha512sums_aarch64=('47c1384144e1bbd886307a2ac719b54397f8cc122a40ab66e3e4fe20bce974698ba19ba8f6b7e39eec178b63829e6da28d9139497b665a462e8c76abeb5a3a8d'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  '0bbc34ae7299f5a681de75637df9b9d23f327bd267c1345336911aa97bc7c2bdf564a2532f47f25842b92b8cb9cecf20466aa160967b656aaa8b8ae61d9e07c5'
  '75ae3210ab089f58f7a76232df0655ef8e3ecc838dcce1f6c81ca608077b67d53edf45cc19f1d6a17e08ea4b11b92ae6fd5317853db99ba6151f4581e6d48383'
  '2898eabc970605522108d260364695d8dc7027508901eca4dda735aca9e8daacea86e73c7c85b1acdd1a5343c4bc055837d0db131afc9ec0a6b51316f31ce06c')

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
