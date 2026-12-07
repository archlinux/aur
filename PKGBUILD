# Maintainer: ZilloweZ <zillowez@proton.me>

pkgname='zoi-bin'
_tag="Prod-Release-$pkgver"
pkgver=1.30.1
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

sha512sums_x86_64=('cd3dd0280f6a2763eeee78cf1d84fa5285b0797efc31b466961e954ffd91ea00bb2528119811bca07f3321e8977b126b8bc7fc6872cdfba6e896c3e60e38bc41'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  'ff6a205fe66678a4fe2d5a11426935d2388beb184b51310468711a2168678fb2d8b5f5dd221e3d9610c0423a9288936b8ee32b322d0d61b5492713169ba56aa5'
  '5a91824ab02ce1ebff33bcb8651d78943c08a33f90b5a71dc4a7f18a6593904428c2684a8dc0fd7ad183ad37ccc4c3f53003d6f0e10391e7ff0d11ba311fa5d1'
  'da78afb4839560c15760e9a69dddc6a976cb5bffab397aaac66faff4c0fc5255c2503a863b8b51a503003897a251c5166f82bc252dfb7cba3156d59911544873')
sha512sums_aarch64=('ec792ed9965a18897cf26cffe1041bcdc381532ea338dbd9206d89fe2c5b6a202044061c1ee2e67dbd2dce8a87b9e5ca76b27baee057845437a007593fc0b1c9'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  'ff6a205fe66678a4fe2d5a11426935d2388beb184b51310468711a2168678fb2d8b5f5dd221e3d9610c0423a9288936b8ee32b322d0d61b5492713169ba56aa5'
  '5a91824ab02ce1ebff33bcb8651d78943c08a33f90b5a71dc4a7f18a6593904428c2684a8dc0fd7ad183ad37ccc4c3f53003d6f0e10391e7ff0d11ba311fa5d1'
  'da78afb4839560c15760e9a69dddc6a976cb5bffab397aaac66faff4c0fc5255c2503a863b8b51a503003897a251c5166f82bc252dfb7cba3156d59911544873')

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
