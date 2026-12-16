# Maintainer: ZilloweZ <zillowez@proton.me>

pkgname='zoi-bin'
_tag="Prod-Release-$pkgver"
pkgver=1.35.5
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

sha512sums_x86_64=('51bbefc313103238da0b36772990764a92130111d47387d8ae85dc19cabf485946613e667ad5c0ac67ee485d232e618e4d241b14b74e815511a44140d1c43c98'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  '13162071dce4421ac8639d97aed287c840bcfefa5ce28fbcbd22db86c7db3a5f5e42a5724e6f3af677570575634cd1b8d0edf9fb00d462f985231eb9b8d4214e'
  '81c4d4b66ebf6fcd69d3375355c2d3ef20f8351b49638a77c2ba5d0a468773b3d3736731fb4a2776edc5b3ad7839b629c8d8b7d0c3b2c5745c3e9877bce15e12'
  'cde33b55a7a62c4f79115738b63fc1b4bb6bf5e68fd5dd8a8480564976eb7e080696b6acffed8d22a74649f500135c82b8ae9131d2dafa960623cdea0abab013')
sha512sums_aarch64=('c3596b38fca1f1721c88c4d78d2c6e9f705cddea2f010995d2cabfbf41bf7e87ab139f48524048ca7b09a9cc0a47841e66923c42825f6c94cf95771c18ff98b0'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  '13162071dce4421ac8639d97aed287c840bcfefa5ce28fbcbd22db86c7db3a5f5e42a5724e6f3af677570575634cd1b8d0edf9fb00d462f985231eb9b8d4214e'
  '81c4d4b66ebf6fcd69d3375355c2d3ef20f8351b49638a77c2ba5d0a468773b3d3736731fb4a2776edc5b3ad7839b629c8d8b7d0c3b2c5745c3e9877bce15e12'
  'cde33b55a7a62c4f79115738b63fc1b4bb6bf5e68fd5dd8a8480564976eb7e080696b6acffed8d22a74649f500135c82b8ae9131d2dafa960623cdea0abab013')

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
