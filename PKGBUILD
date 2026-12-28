# Maintainer: ZilloweZ <zillowez@proton.me>

pkgname='zoi-bin'
_tag="Prod-Release-$pkgver"
pkgver=1.42.0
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

sha512sums_x86_64=('894c84013fb038600e2760cf8521f1fd32430e2d110f998b7ca43a4ca7b876e9f378f3dfcbfe4d3211878531f7e213d4dc5d9ba3084aeddaadbc802ccafbaa70'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  'fb653c3e8fd545e76a7012a78d2ff4b1f6fbd3b101472e418474c0dd5b99b574ab800db91a3e6b9f099712bc89054768dfae81e8990a268c744a21f396525d15'
  '8e1ee333356a4cf2137a76184e0e577897194f240e87152c0eb2f13df3a3048108aa9547065239e4fa801576089dee45e22bdc87aa5498cff60710e2b530ed47'
  'e493b1b510717ab4a51b4f3a14557a6ff746eaaffd69a4436ce4e0f0825c310b2b28df5348daa8e4724d4a31674f0566c57db6f31993d3ff34e5b76e8477a1d9')
sha512sums_aarch64=('808dd8a8877676d21c46752fc177a2eecbdab4bf29aa5f572c3ed54f97bce3ccf0437ffa57bbca5c93c585dd8500b64b1c25427e957f170a1bdf182b26bc262e'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  'fb653c3e8fd545e76a7012a78d2ff4b1f6fbd3b101472e418474c0dd5b99b574ab800db91a3e6b9f099712bc89054768dfae81e8990a268c744a21f396525d15'
  '8e1ee333356a4cf2137a76184e0e577897194f240e87152c0eb2f13df3a3048108aa9547065239e4fa801576089dee45e22bdc87aa5498cff60710e2b530ed47'
  'e493b1b510717ab4a51b4f3a14557a6ff746eaaffd69a4436ce4e0f0825c310b2b28df5348daa8e4724d4a31674f0566c57db6f31993d3ff34e5b76e8477a1d9')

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
