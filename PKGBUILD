# Maintainer: ZilloweZ <zillowez@proton.me>

pkgname='zoi-bin'
_tag="Prod-Release-$pkgver"
pkgver=1.29.35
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

sha512sums_x86_64=('aee08a0514bc22bbdbef347b6a549e3b952a70e77d1184ddb5f8323553869894f23a2be9ffb3ae643d5d5cd882dffb7ecad462094257e563ca97e9f3b8250c64'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  '1abbab118ce3df741a11c5af2e5aa1c2b3f2ca3c5d01726300dc68f9a244daa314a323534bf7434ad326dac58e2bbd4a58e2cb2baea60c9f54dc34aec5d7c998'
  '7150ae80d069514f38deb652bac39e74ee663d47878853d7ad1c47318a6c55e17b2638c5a9b65e7bdc967c69ef4a0350b854709b77b35bc95295c914c07d503a'
  '95d63a02937267e8c5b2c2c68eab34de09dc5ee0f84552c6710553f658fafc2f1732c666ea96ad68c1ed146901ffed0031f5a804d1d4896b6dc0a68ccbc17020')
sha512sums_aarch64=('c45b6ea6f738c6bd468b2dc879661aa316fef4ec192120c10687d5f687949a8c1c3b4bb97554150bd84aa61572d70b14797686189026c157abe9b0701a892651'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  '1abbab118ce3df741a11c5af2e5aa1c2b3f2ca3c5d01726300dc68f9a244daa314a323534bf7434ad326dac58e2bbd4a58e2cb2baea60c9f54dc34aec5d7c998'
  '7150ae80d069514f38deb652bac39e74ee663d47878853d7ad1c47318a6c55e17b2638c5a9b65e7bdc967c69ef4a0350b854709b77b35bc95295c914c07d503a'
  '95d63a02937267e8c5b2c2c68eab34de09dc5ee0f84552c6710553f658fafc2f1732c666ea96ad68c1ed146901ffed0031f5a804d1d4896b6dc0a68ccbc17020')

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
