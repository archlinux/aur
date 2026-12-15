# Maintainer: ZilloweZ <zillowez@proton.me>

pkgname='zoi-bin'
_tag="Prod-Release-$pkgver"
pkgver=1.35.3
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

sha512sums_x86_64=('ea7e18ba67d61b5c9a4a03ab8c424e51c3e5f3140c71d1a5b08cb8225c2a99317085d819fe3247ed3fec71eb4445875efaac83e382e99baab54cdd0352c9a25f'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  '9815e0e8858a1248f42c73d38788967d1ceee6cfb7ec708e56839608a6e6eb3f71a9faf914872559036fc5c1948bf1ba5d3010272686ee7411d43cff508ae4cb'
  '988700990c636fbfd9e011c32a83dc5ab0dee41c968ef9392556c4b669bb5f5475810e1d59a8534455350be8d1ae053ffa5b7a56f5c938099f4269c56551fe36'
  '9247e864cf89da596b4e0f616d2d2b80a94d79009672e68fd74f12540dd5817aa81e7a442ad6bad2bb0f76bc0712088aac3b94aed29a295ffcaf960b16dcc783')
sha512sums_aarch64=('302936bc90fb1cd7777faaf06e79b9cfe0450033f1f7dc207d9b6d232c0c505534eb8270cca5b60b077fde818e37e893c3ff0424fba114a16f6b46eafc2ac106'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  '9815e0e8858a1248f42c73d38788967d1ceee6cfb7ec708e56839608a6e6eb3f71a9faf914872559036fc5c1948bf1ba5d3010272686ee7411d43cff508ae4cb'
  '988700990c636fbfd9e011c32a83dc5ab0dee41c968ef9392556c4b669bb5f5475810e1d59a8534455350be8d1ae053ffa5b7a56f5c938099f4269c56551fe36'
  '9247e864cf89da596b4e0f616d2d2b80a94d79009672e68fd74f12540dd5817aa81e7a442ad6bad2bb0f76bc0712088aac3b94aed29a295ffcaf960b16dcc783')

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
