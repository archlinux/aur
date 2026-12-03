# Maintainer: ZilloweZ <zillowez@proton.me>

pkgname='zoi-bin'
_tag="Prod-Release-$pkgver"
pkgver=1.29.34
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

sha512sums_x86_64=('2013936fc7f08259636e447d92384d4c8704ec42b57f08fba4e0c0699d153d3511f084ed41ec95f0145bebfbab830967676427ee9dc70d9ad175a75964711702'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  '6491681cdac8676afcedfda89b90e033bcff3bb83dd35f1fe6dc91419738739aa84e3dc1b59fab3f382b9f180af87bcb87dad1099d7c8d6a6e020b16cb296df4'
  '94e59e809ff4b2ce3eb5c30cc248a6dc50d42baf1622ca9276031a9cdf607d3db3897c324e47b62d3ff6f264bafda836a2d58a72e1a93b97b94d57173091eb3a'
  '0a33d0f8a27b927e28013267a5caafceb22f87f1f81fb674688cdf36d5f32c337007743b4e22b9b8e7b4f85b44026952a43341e7214fe6ee92e96b94ef531448')
sha512sums_aarch64=('d66414e907909839c52124cd0e1897d6e993e7b203d2476ca9b9f76ddd29468f99201b55e7df1130b593bd251f76cf18771695865c35f7838fec2c3b636dd25e'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  '6491681cdac8676afcedfda89b90e033bcff3bb83dd35f1fe6dc91419738739aa84e3dc1b59fab3f382b9f180af87bcb87dad1099d7c8d6a6e020b16cb296df4'
  '94e59e809ff4b2ce3eb5c30cc248a6dc50d42baf1622ca9276031a9cdf607d3db3897c324e47b62d3ff6f264bafda836a2d58a72e1a93b97b94d57173091eb3a'
  '0a33d0f8a27b927e28013267a5caafceb22f87f1f81fb674688cdf36d5f32c337007743b4e22b9b8e7b4f85b44026952a43341e7214fe6ee92e96b94ef531448')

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
