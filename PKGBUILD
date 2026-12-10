# Maintainer: ZilloweZ <zillowez@proton.me>

pkgname='zoi-bin'
_tag="Prod-Release-$pkgver"
pkgver=1.34.1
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

sha512sums_x86_64=('2829c3db6a58a5265f880e392b6cf30043ad8333cca9ca19fa495c47730f76b86403859156aba7448b84841f219e800fe74ae1eafc9d63fed6f35d690e5a3628'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  'f204dcda204865d3609ec8ec8f9d41ecfde3a98e870fb578faf56350f3dabb61f6328ff43000c483fde3f5c75d3b8013ebebb29ec896879c2c86e6ba1f8d7d2d'
  'fff09cb6a3e8a46d7ed93a211fa046006f0bd5501b1034388f68bd143f3e8103061dfd57f0b6e77d9b49254cb269a4615d2009456b4e04f6b5dcc48f60b5ae7c'
  'cc0937a828f4bc07c6892c27bb5fff6887c4d353cdec2a2f0dc1ef2f139ba27d2a6d5561382d6dbd5e0c350b93c76cc9dfb28b3c89f672f790a7729120e9c7de')
sha512sums_aarch64=('99ad44444b6a18e12e0b0fe7c8ad75bace6d9cf42f11c5b5c9dbb1baa86ac591e77077c3a380aa5f832f706473554016a04d9334490e09fc3b4f487c58e13da0'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  'f204dcda204865d3609ec8ec8f9d41ecfde3a98e870fb578faf56350f3dabb61f6328ff43000c483fde3f5c75d3b8013ebebb29ec896879c2c86e6ba1f8d7d2d'
  'fff09cb6a3e8a46d7ed93a211fa046006f0bd5501b1034388f68bd143f3e8103061dfd57f0b6e77d9b49254cb269a4615d2009456b4e04f6b5dcc48f60b5ae7c'
  'cc0937a828f4bc07c6892c27bb5fff6887c4d353cdec2a2f0dc1ef2f139ba27d2a6d5561382d6dbd5e0c350b93c76cc9dfb28b3c89f672f790a7729120e9c7de')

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
