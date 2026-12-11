# Maintainer: ZilloweZ <zillowez@proton.me>

pkgname='zoi-bin'
_tag="Prod-Release-$pkgver"
pkgver=1.35.0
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

sha512sums_x86_64=('b537bbab4c5e21be60e8eb98eca45ea143b09cdb9e5f558ed0be91c33c34625e55661d5624b616fb2a554dc83fd9ddb1433202fff35ba6f1ecd5d853a8efe98b'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  'bc5ce6c1e1faee52a257617817b2b746267f6d3efdc0385abd05841c5addd015883279a8b035a30696f194ae0e5c8df2f956679821a0424125a221758050cc3e'
  '18044e2694fce64886e5e12b8451d107d74ff8fca82e113878b636b74b4a8fb060d2477a42ce8691182c66e6d51fc7ba1cb503a16c75a5d3f2d874bda583a98a'
  'dbe6dae7d8607c39dfc0b3e94ed7f55d9d1ac55b39ae684f56be658d5ca11f63a832761767c549a91f05b64a16b91abecb2a5d94b27ae4d51bd2714a1750e49c')
sha512sums_aarch64=('3c33dfaea26fba865a21ff6339c7aecdf69758c390781073f022f7218db589dd2dadcfb4eb1685ce1c0f44abebc6276578dc19e175f2009d9728d86e165be2a3'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  'bc5ce6c1e1faee52a257617817b2b746267f6d3efdc0385abd05841c5addd015883279a8b035a30696f194ae0e5c8df2f956679821a0424125a221758050cc3e'
  '18044e2694fce64886e5e12b8451d107d74ff8fca82e113878b636b74b4a8fb060d2477a42ce8691182c66e6d51fc7ba1cb503a16c75a5d3f2d874bda583a98a'
  'dbe6dae7d8607c39dfc0b3e94ed7f55d9d1ac55b39ae684f56be658d5ca11f63a832761767c549a91f05b64a16b91abecb2a5d94b27ae4d51bd2714a1750e49c')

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
