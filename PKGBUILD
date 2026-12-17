# Maintainer: ZilloweZ <zillowez@proton.me>

pkgname='zoi-bin'
_tag="Prod-Release-$pkgver"
pkgver=1.35.8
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

sha512sums_x86_64=('10483aea7170aa5c8194b992ac988605928e27cd4445f5cf0930a665d832927c2318e9dfdfff4ae845f19bcc472ede306a16221876cd6ef850ecd2d2a8cdcff9'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  'f2a01cf375d8840502dabfaaabcc7b4213105ed92b22fe47dbb0727c2c3c839a34cfb3607b1fbdafd1710cf5fc18b82f721d9a53ce8a7978dab3389a715c21b0'
  '171c4731bcd2f668550a2878cf2dee540e1a414488e8e2a516da93b774f9c2997e951b7e04dafe558b5b89ea8784505152e411164c6f9aef5e50c6723b8b8466'
  '5740830945cf19a895b9d461ad3113429c76aca18155c6e4c2b9c3b61d3cdf2661a2a3aea28cd406cec4456765a701f4598963b5bab691caca1e693123c33abb')
sha512sums_aarch64=('5200f6fb9ef814ff32cb0d58f4135e8d7f779c92f5bd7d1208ac12a125e025145d2fa1061fc07816f0ef96b778989e7774290221c364cc62b25d1319f4e5c554'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  'f2a01cf375d8840502dabfaaabcc7b4213105ed92b22fe47dbb0727c2c3c839a34cfb3607b1fbdafd1710cf5fc18b82f721d9a53ce8a7978dab3389a715c21b0'
  '171c4731bcd2f668550a2878cf2dee540e1a414488e8e2a516da93b774f9c2997e951b7e04dafe558b5b89ea8784505152e411164c6f9aef5e50c6723b8b8466'
  '5740830945cf19a895b9d461ad3113429c76aca18155c6e4c2b9c3b61d3cdf2661a2a3aea28cd406cec4456765a701f4598963b5bab691caca1e693123c33abb')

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
