# Maintainer: ZilloweZ <zillowez@proton.me>

pkgname='zoi-bin'
_tag="Prod-Release-$pkgver"
pkgver=1.34.0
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

sha512sums_x86_64=('465aec7d86c2dbbb8a39d5a346b4594dd33ada4f26ed073c09ef6015c6779358066f24960af95158fbaf92836f12eb41fd929e69b15253bfad3ca6ef5df75bc0'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  '63adc6ddfa0a624344f07460790daf6269b79bd3c40ac6fb3b43312e6cd3b510b81163b8f6b1947d31848c86c1329d8fbbdb20a2edc46047f7dbdc53e16147f8'
  'bb2af79eca3548c5268a1b34637fa28fcdaecd23ee37ddb65349c51d114dfc3a2001ae3835b8241dbd29cac22909a40051284a7db8a9417d280fea437bf59376'
  'a4a396098f179e9d5747857f328472c2de40d3c3967b220af88bcd0740d179e9d22b7e06469ddf6ac00d6fbef8b32c532c7c44d11ce454f90b65908df015423a')
sha512sums_aarch64=('c62a9ecb9c41a4fc76cc2697a194e8ee493aebb42b47b0bf598c253cdd7c745da5aeccb2cc3f4961fe5aa00293a259bb7dbbf5e43784409d1d1cde0707c99ec9'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  '63adc6ddfa0a624344f07460790daf6269b79bd3c40ac6fb3b43312e6cd3b510b81163b8f6b1947d31848c86c1329d8fbbdb20a2edc46047f7dbdc53e16147f8'
  'bb2af79eca3548c5268a1b34637fa28fcdaecd23ee37ddb65349c51d114dfc3a2001ae3835b8241dbd29cac22909a40051284a7db8a9417d280fea437bf59376'
  'a4a396098f179e9d5747857f328472c2de40d3c3967b220af88bcd0740d179e9d22b7e06469ddf6ac00d6fbef8b32c532c7c44d11ce454f90b65908df015423a')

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
