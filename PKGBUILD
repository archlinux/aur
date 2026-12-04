# Maintainer: ZilloweZ <zillowez@proton.me>

pkgname='zoi-bin'
_tag="Prod-Release-$pkgver"
pkgver=1.29.38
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

sha512sums_x86_64=('91e159ddcf73219c3dd337e10efb8b56502fffe9411eb1d014c8d0796869a4664b46733ac89936bad18348fa076b35fe751492120de0523f5412aad0d64812d6'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  '902439c47b61f827beaf026eeab1c6de29fa6ad3bde34ddbbe2e42a25876d2563fb8c16585f4d33f8246372ad959bd1abc9b89f3ddb948b77ce5556b2348d52e'
  'e3cf26418857d002763010eb8a5485beefce627b1b47ced699bfb5875bed1e616aae990b45594989fbbe37c1d9bc29c17d0fd52cc4fc9d64d1d6196025a10ee2'
  '213fdca6d79abe806a94b2d560337224277396e70bdfb92aff4cd8f69d19faeb8d5719006dc3d797de261b10f321d2ccb90d53290aa097df7cc63972fd2dead2')
sha512sums_aarch64=('dd55755d33951ff4bfb7cbacc6af80aa54efe8ac61b9837ec962fa933338c4fff532dbbdb20af5c91413e16fa456c9b57ad3d910e721406ad0131161da9a5ff1'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  '902439c47b61f827beaf026eeab1c6de29fa6ad3bde34ddbbe2e42a25876d2563fb8c16585f4d33f8246372ad959bd1abc9b89f3ddb948b77ce5556b2348d52e'
  'e3cf26418857d002763010eb8a5485beefce627b1b47ced699bfb5875bed1e616aae990b45594989fbbe37c1d9bc29c17d0fd52cc4fc9d64d1d6196025a10ee2'
  '213fdca6d79abe806a94b2d560337224277396e70bdfb92aff4cd8f69d19faeb8d5719006dc3d797de261b10f321d2ccb90d53290aa097df7cc63972fd2dead2')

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
