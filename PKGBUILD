# Maintainer: ZilloweZ <zillowez@proton.me>

pkgname='zoi-bin'
_tag="Prod-Release-$pkgver"
pkgver=1.40.0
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

sha512sums_x86_64=('e1ad619bbd01811d5d1641834626abeef20291df0c8b6f022fb120904a729d462518f1e095d66caf3412d11de87dc844b2d993e974a70bf13e0ffd159a4e9788'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  '13eb6e7cc1bf65ee8f06cd3d622a2d31845e8f7c978db13373ed4a87a1d0f68f96d2cc993e052657d2d8fce286c65343a53c4f763f9589bf208790a5d9fda05e'
  '5ada11e76a68e370cb56e26e46c30c12b58cb7b948a2b3b0025ad43160a8c367d308caa4df1f5542c32389f605a21729b5d06b3db450324b1ffb3fabd55e1631'
  '051c2395888f8e4fd1fd35be53129f0313690528bdfd948020f448620ffb1558e9f541fadfa759dca3cb3d8e3143e68e731ad4e5e817d130468ccdd0fa8abaac')
sha512sums_aarch64=('bedf457123c4b27fdf36ad5badc997e5c411748b86205b6b965573fb90b936bc1fd66dc2f75953aabff9b9858122c4c6bf56849c5bb279bc36b57c2706d25390'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  '13eb6e7cc1bf65ee8f06cd3d622a2d31845e8f7c978db13373ed4a87a1d0f68f96d2cc993e052657d2d8fce286c65343a53c4f763f9589bf208790a5d9fda05e'
  '5ada11e76a68e370cb56e26e46c30c12b58cb7b948a2b3b0025ad43160a8c367d308caa4df1f5542c32389f605a21729b5d06b3db450324b1ffb3fabd55e1631'
  '051c2395888f8e4fd1fd35be53129f0313690528bdfd948020f448620ffb1558e9f541fadfa759dca3cb3d8e3143e68e731ad4e5e817d130468ccdd0fa8abaac')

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
