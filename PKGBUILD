# Maintainer: ZilloweZ <zillowez@proton.me>

pkgname='zoi-bin'
_tag="Prod-Release-$pkgver"
pkgver=1.29.40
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

sha512sums_x86_64=('57827f00ac9770379838fa0e87665fc4f246ce6195dc7656cf57598109a0b16df90290bb5d21ea1e58839ebd94ef7cf9a152b6ec68db9e78b3162ceee2e7ef7e'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  '19271627091a21c5afb6d0fecfa58cad211ace8611460020f44fbbcd3e74cb3bfa46730c5e7c3e685bb8517972e3ddad53ff85eebb5789959b74d42ecbf58d07'
  'f7c8f004535b453028b1a72ce0487fd130b275a681247300a1bc1d38eabace8375e3db28148fd249e4ce236b550ee770b021df407ee08b9f268abae5d17a6838'
  '557ef143256f6c6cf3bb1f0b60eb8f4652350d35efc0a3579ce1dbb43479653992a17a9b90080c998358ecb912ebe191043fceae9ba74ec5d271ca53ce68c9cd')
sha512sums_aarch64=('ad68c528f3215b3844457449e250e6bc5db1689be6617e8b0d39bd8514b4259be59c9061d674325238f955a92aad22489550ce6cd4e2493878543acb57a44ea5'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  '19271627091a21c5afb6d0fecfa58cad211ace8611460020f44fbbcd3e74cb3bfa46730c5e7c3e685bb8517972e3ddad53ff85eebb5789959b74d42ecbf58d07'
  'f7c8f004535b453028b1a72ce0487fd130b275a681247300a1bc1d38eabace8375e3db28148fd249e4ce236b550ee770b021df407ee08b9f268abae5d17a6838'
  '557ef143256f6c6cf3bb1f0b60eb8f4652350d35efc0a3579ce1dbb43479653992a17a9b90080c998358ecb912ebe191043fceae9ba74ec5d271ca53ce68c9cd')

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
