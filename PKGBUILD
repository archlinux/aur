# Maintainer: ZilloweZ <zillowez@proton.me>

pkgname='zoi-bin'
_tag="Prod-Release-$pkgver"
pkgver=1.35.4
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

sha512sums_x86_64=('70a21ec31e4b3faedd1a8076842128a5dbd0f8bb92995f5f836dbe68fdb59896dbd777180853d6e0d9e8c436678e0e5f5301b125296ac6bb46db6ed1277772c0'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  'ecee26200090d84cd41b272b7e2195f51eb0e4e916ee8bac3d24bb8de759faf66dc3a3034d673197eae60b020dd6e096d57f844b4a688161bd83597d5a99f429'
  '58d97d7455eb7f26bca73aa3535bd481512477f408a662b6c93bc4816120bbdb39df588457f2831c1a881e33536053aa368564a19e3d0c1e726fc71afa82d11b'
  '235058a1f23d7a285b3c082c0aa7ae85d3db7684d534abb1edff85bfba0890724d2083365e973d052015b75a01b14f7f3fd32a8a647bb1c8b4f1a14badcc59af')
sha512sums_aarch64=('22e2e12a4fd63d29854fd80736b85be215281173e2116d965fc5e0691d44d07a371a685066d1687ec1d070a5458aafe6990309c84430fb79c0a7e039f8ed2239'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  'ecee26200090d84cd41b272b7e2195f51eb0e4e916ee8bac3d24bb8de759faf66dc3a3034d673197eae60b020dd6e096d57f844b4a688161bd83597d5a99f429'
  '58d97d7455eb7f26bca73aa3535bd481512477f408a662b6c93bc4816120bbdb39df588457f2831c1a881e33536053aa368564a19e3d0c1e726fc71afa82d11b'
  '235058a1f23d7a285b3c082c0aa7ae85d3db7684d534abb1edff85bfba0890724d2083365e973d052015b75a01b14f7f3fd32a8a647bb1c8b4f1a14badcc59af')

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
