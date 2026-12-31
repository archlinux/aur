# Maintainer: ZilloweZ <zillowez@proton.me>

pkgname='zoi-bin'
_tag="Prod-Release-$pkgver"
pkgver=1.44.0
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

sha512sums_x86_64=('eeaeb8f5a8235b9f2d8d853025e8ffb434bcff3372e35167710c33355620d6e576bb6dd9c1316c9ab16c18892e3b8b854e4189d5e308189fcc3023383c3f8738'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  'a191e0bc549f0b642fc3be7c89519b461e94c8c58a0306d2f4c2d94e7d5071c84c38b3026c0e658c809ab826ffb06d058e0b79a72c536c8ea2cb8cd44abcc2c4'
  '5af73df70249c6b092d1edbf3269c76800004220a32fd75a30c6d686acd45cafe74ce34b9069cc1a25eb46c6f11a8c765bb97c1839643dbdf0d6e7a39cf502c4'
  'cc0ab9df8f16d9f269b2de4dddeac08e41ede77ec1e71c7011e09feb553af3ab379141a66299842ef511a423faa5970c6a8a49fe78af83247c5c521b534d713e')
sha512sums_aarch64=('09f5dd0a7c698388de74018f4d9004466263d1c308f88a170346316d97ce6e697557b62b64ac68cf42baeb18213cb3a8202b51461872f53005349031e45bb65a'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  'a191e0bc549f0b642fc3be7c89519b461e94c8c58a0306d2f4c2d94e7d5071c84c38b3026c0e658c809ab826ffb06d058e0b79a72c536c8ea2cb8cd44abcc2c4'
  '5af73df70249c6b092d1edbf3269c76800004220a32fd75a30c6d686acd45cafe74ce34b9069cc1a25eb46c6f11a8c765bb97c1839643dbdf0d6e7a39cf502c4'
  'cc0ab9df8f16d9f269b2de4dddeac08e41ede77ec1e71c7011e09feb553af3ab379141a66299842ef511a423faa5970c6a8a49fe78af83247c5c521b534d713e')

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
