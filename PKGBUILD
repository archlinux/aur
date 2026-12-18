# Maintainer: ZilloweZ <zillowez@proton.me>

pkgname='zoi-bin'
_tag="Prod-Release-$pkgver"
pkgver=1.37.1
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

sha512sums_x86_64=('ee4374cdec9e0b8b7533e18bf082c9fbb4708e9d7e70ce68ebef634fc7ebd990050d2c2d99af37a7a54fcbb3adbc04e018421513f8a359565c3b8b71196ce8d4'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  'e2ed79472c5971b27538064953353497d45a301613e250fd5443349202dfcc28582940e06a6be6c061c235739b19d1e7a9e4e765f84817c307ac2d754bded4d5'
  '94ecaae1d07179826953ecbf0f4c19df15b9a0533c94a91801e51993a83e2dad5aabc05b30ca08fc6b75078f62b0724c0db5c0f1a9e7c0d8efee78fbb6540ddf'
  'e30142f1cedecb4fccfe5cb114059e46c2b775c85d6e211a2629f2ece51adc6265aa4ead989fe306796397c38df8bcd77ce08a182847443b95df529706a8fe1a')
sha512sums_aarch64=('d6b73e275e57f95b29d18e195eaf8579c999387d81213c517ed11779de82fb8a0b4e23bd5e79bb232d5abb473997fd88dd78493b08adf18d68254b7fd59600d8'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  'e2ed79472c5971b27538064953353497d45a301613e250fd5443349202dfcc28582940e06a6be6c061c235739b19d1e7a9e4e765f84817c307ac2d754bded4d5'
  '94ecaae1d07179826953ecbf0f4c19df15b9a0533c94a91801e51993a83e2dad5aabc05b30ca08fc6b75078f62b0724c0db5c0f1a9e7c0d8efee78fbb6540ddf'
  'e30142f1cedecb4fccfe5cb114059e46c2b775c85d6e211a2629f2ece51adc6265aa4ead989fe306796397c38df8bcd77ce08a182847443b95df529706a8fe1a')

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
