# Maintainer: ZilloweZ <zillowez@proton.me>

pkgname='zoi-bin'
_tag="Prod-Release-$pkgver"
pkgver=1.37.4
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

sha512sums_x86_64=('b97fa91e1c019bf5a10207251e2e84434a466e2e86eb1048afed3aaa12e07dd8bfd56d795f170e2fb437f0476c64d328d9c7348bd7146766ea534b6c3ef5e3c9'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  'cff4a84f531e60f5611cbde2466dd9023884a02fb92fd5ff3e41a782e1bbdfaee6a6b5d02f8f84e6f8d7ba4d2f27c210852c565a650d9e91b6504dbf5a603c50'
  '1ecf0d8dddf1ec4d633d8a4e062df6c9ed8dd4f937967f499725faad472238e81e252508c4b2aecc1c39a21afd780238c6ca17de009f4906e039fd51e2773916'
  '35345d4c15ac202abc5aeb9ee768ff942e05d5c5bf9241409a84212d4757346102141cf97a1ab0771c093baf98f59a4708dbb51fac66b926817f6f5f790fc12a')
sha512sums_aarch64=('16606a1059534ebc2d8340714bae6b4c7c99b7f56b492d3031607acbb0817ba99d2c2a0cabb7303cd02b41fd2d15b4dc812f099dd0e9dac07ac87ece68f7a1e8'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  'cff4a84f531e60f5611cbde2466dd9023884a02fb92fd5ff3e41a782e1bbdfaee6a6b5d02f8f84e6f8d7ba4d2f27c210852c565a650d9e91b6504dbf5a603c50'
  '1ecf0d8dddf1ec4d633d8a4e062df6c9ed8dd4f937967f499725faad472238e81e252508c4b2aecc1c39a21afd780238c6ca17de009f4906e039fd51e2773916'
  '35345d4c15ac202abc5aeb9ee768ff942e05d5c5bf9241409a84212d4757346102141cf97a1ab0771c093baf98f59a4708dbb51fac66b926817f6f5f790fc12a')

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
