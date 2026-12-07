# Maintainer: ZilloweZ <zillowez@proton.me>

pkgname='zoi-bin'
_tag="Prod-Release-$pkgver"
pkgver=1.30.0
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

sha512sums_x86_64=('5a0cbc9eb446e8a6607aac30a761d823f011cdd32125c894c121d98b7a723eb3eb82930663047fe6785dbac327c2cac60f4df7dd685ec9ea4e418a85bb20a2bf'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  'ecd5ca6f40e5ecccda9f1535b901d68e17e0a4b6cad73e1823dca3ef5a9e11ea0f06d6172c5fcad2f49588531d4676585893e07dd64aa266eff8836b302528ac'
  '3fe53e2a2b6b1981e3bd5c8d82b6da078b33e65631ffd7073c1a7333f9bef118bf98b33cfb643dbbd8024aeb5c2ddb71949434f89aa41a196cbdec7880fcc84b'
  '94e61501b8c716cffffa9e82d527e6eca2ee94dc03ef5c5e71367da15c6ff4a6bb208dd17930ddb2b782130c13ea2875d1c084010b0f4971602779d27b9e8123')
sha512sums_aarch64=('50d622cc65b7e25e010fdd44e74cbc9cd6492da15288179739e36e3d621774dd16f3cbafe2d43a4b4189c7f9756c4db84b964ed1c089b04de68f73389d5b84e4'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  'ecd5ca6f40e5ecccda9f1535b901d68e17e0a4b6cad73e1823dca3ef5a9e11ea0f06d6172c5fcad2f49588531d4676585893e07dd64aa266eff8836b302528ac'
  '3fe53e2a2b6b1981e3bd5c8d82b6da078b33e65631ffd7073c1a7333f9bef118bf98b33cfb643dbbd8024aeb5c2ddb71949434f89aa41a196cbdec7880fcc84b'
  '94e61501b8c716cffffa9e82d527e6eca2ee94dc03ef5c5e71367da15c6ff4a6bb208dd17930ddb2b782130c13ea2875d1c084010b0f4971602779d27b9e8123')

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
