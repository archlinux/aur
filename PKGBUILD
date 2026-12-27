# Maintainer: ZilloweZ <zillowez@proton.me>

pkgname='zoi-bin'
_tag="Prod-Release-$pkgver"
pkgver=1.41.0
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

sha512sums_x86_64=('97a761052b86f2825b4dcc8dca897f00a317e8be962a4c7f4b3af718d443f5322bef5be00b5bb381ebb1148f822163bf25583e4914149d1652cc8850f9708887'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  'c122f960b3453e801c732b5a4a65a3860a1a1d5ae69f047ad65c63952eca5092e588eecb6fb97bc26d54f4fb399b0df2afd417ddd8da3fefc92c5e6d495b125c'
  'af04f785fc77ea80535ac184a1b497ae1eb7ca2456863b81d09b282469e3ccbca8ba8c7974ec277de642ebe269bf65cf4db9e08e79aba4fdaf9f4e53714199a4'
  '0dedf3f32d8f5167a98a5c5a097cf3973b8276f947fcf5d5d3137c3aa9f0a8e398e9f42b94fcdc64df8db33361adad36ac071f0752f450241cacde141d192944')
sha512sums_aarch64=('41cad4073c1d012e363c2831f75a02ca3573d3c13d109c5d639cbf800ff645a83e0f3b592558a5c8d75b5a564c1c05359cd31bb8746fb33d901b9effc182e1f3'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  'c122f960b3453e801c732b5a4a65a3860a1a1d5ae69f047ad65c63952eca5092e588eecb6fb97bc26d54f4fb399b0df2afd417ddd8da3fefc92c5e6d495b125c'
  'af04f785fc77ea80535ac184a1b497ae1eb7ca2456863b81d09b282469e3ccbca8ba8c7974ec277de642ebe269bf65cf4db9e08e79aba4fdaf9f4e53714199a4'
  '0dedf3f32d8f5167a98a5c5a097cf3973b8276f947fcf5d5d3137c3aa9f0a8e398e9f42b94fcdc64df8db33361adad36ac071f0752f450241cacde141d192944')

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
