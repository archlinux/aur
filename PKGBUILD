# Maintainer: ZilloweZ <zillowez@proton.me>

pkgname='zoi-bin'
_tag="Prod-Release-$pkgver"
pkgver=1.38.0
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

sha512sums_x86_64=('ff613713c7685e8442758a5c579c6a65c496c1ee7a114bf7b3fc4bf9d7d84b142d9fa11c867c40ecc5d68f431f8ccfb34246cb7666ce9d13f7a3a9b5af931636'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  'b78ffd1b8ffcec50deba13efa0cdfeab52c808846531d736afc6472df5d50d6c8b45dedb532ba8c6b1efbfb6d2015354512afa2ed1f0cf33c05d9849a4cddfb4'
  '81c754294c6ea6b28f5e089b167f42ddb0c3f7cecbd62da926a41da9a2f655fce81b4ed7cf9946de0315428abda1e46f2381c172562a8ffa118c50c9cba2b974'
  '75be3f530bd8ec1ce8f71d030f5cc4b5b1f84debdf9792d5a7163c082f7d8c82bea3586e67e7cb3c3a09cb016da2a69f141cd4cd7bac9d58d30659398d520f9f')
sha512sums_aarch64=('baf8a8c6aa511f1ab99c78b01644a34baa312788ef75a770b53198a720e791717066d70e561ac2ed24f71291e597830ba175cb4381385e23c10a08cb7b1a7c48'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  'b78ffd1b8ffcec50deba13efa0cdfeab52c808846531d736afc6472df5d50d6c8b45dedb532ba8c6b1efbfb6d2015354512afa2ed1f0cf33c05d9849a4cddfb4'
  '81c754294c6ea6b28f5e089b167f42ddb0c3f7cecbd62da926a41da9a2f655fce81b4ed7cf9946de0315428abda1e46f2381c172562a8ffa118c50c9cba2b974'
  '75be3f530bd8ec1ce8f71d030f5cc4b5b1f84debdf9792d5a7163c082f7d8c82bea3586e67e7cb3c3a09cb016da2a69f141cd4cd7bac9d58d30659398d520f9f')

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
