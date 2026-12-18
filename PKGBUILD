# Maintainer: ZilloweZ <zillowez@proton.me>

pkgname='zoi-bin'
_tag="Prod-Release-$pkgver"
pkgver=1.37.3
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

sha512sums_x86_64=('fa2fdc8c2669c10b8b8e7bd77b481e550f331aa2240e353902d4b2591fd1c255dc675ecfef47adc690c807b446f674a00449915a6c88eaeabeac09e643ff54d4'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  '51a83a4f9e793f82b2ede33e6026a0d06ac6bdacd480ed725a7a11845ed7bd87bfeef89e01910a07b6bbb164f180fca36690aa7c9db9134c507d4ca495da9a2e'
  'c0704c7adaf0e7f4995937aa28400a62574321a043ba318a899905b23a8a01631475bf80ed7b732da33ac6d4475054e6dfb97899293f58f626cbeeb4de023736'
  'bfe52ea4e12514648af62347b71f437fe5f4d976952a17f2335dd5b46bf2112b6eb5a1d94d7a58fefde149485cdb4c3dd58b21df540be16f098b11ee2b640089')
sha512sums_aarch64=('f4e6cec4d552629fdc335a5ce35fab576936f23b3c4a77d07920a12e6ab502fe8ca8b2070262cbfda0b7823a29dd31498c3493bd0c65abb54e467d6a90fcfd19'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  '51a83a4f9e793f82b2ede33e6026a0d06ac6bdacd480ed725a7a11845ed7bd87bfeef89e01910a07b6bbb164f180fca36690aa7c9db9134c507d4ca495da9a2e'
  'c0704c7adaf0e7f4995937aa28400a62574321a043ba318a899905b23a8a01631475bf80ed7b732da33ac6d4475054e6dfb97899293f58f626cbeeb4de023736'
  'bfe52ea4e12514648af62347b71f437fe5f4d976952a17f2335dd5b46bf2112b6eb5a1d94d7a58fefde149485cdb4c3dd58b21df540be16f098b11ee2b640089')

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
