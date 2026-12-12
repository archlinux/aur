# Maintainer: ZilloweZ <zillowez@proton.me>

pkgname='zoi-bin'
_tag="Prod-Release-$pkgver"
pkgver=1.35.1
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

sha512sums_x86_64=('e4d5311c853f17bddfa3b4b8abfa162d50ae16a85798a038880c8e528f93b96415260206e8516e531add53a267ead3cd87284dab29834c56228682962050bc3c'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  '92d8542814350c243aa693eda6d2229cb04286cbe56d36550d05904594c146c8a5b7136cd56589ab35a2b86b9e4c1e7a3f5341fd69661ee862ac977ecd7776bf'
  '24dd5a5c59261ff36e90b3d2e6b3251b4cce20d0591fc88fd9fd488493e01f41ad1f5ecd8e4f21de83fa7cad738cab5bdbebf3446dfc0b7022fd646a98f13944'
  '282151fde4bffd482f96a25deae79e3d1803748c6984f27bf8674402a219f0020da318fb7a2fdfd3c4e4f7c2a4a330c8e5d42af30155f60113c7f62cda3032cb')
sha512sums_aarch64=('59f60840a0db0a2cf65b9eb9665eb823383b6b318c6bda24ee8e45863f50433fd615280fa9f45ceddaecf2516352ff160d19d0e36d0c121fc5070093407cf1d0'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  '92d8542814350c243aa693eda6d2229cb04286cbe56d36550d05904594c146c8a5b7136cd56589ab35a2b86b9e4c1e7a3f5341fd69661ee862ac977ecd7776bf'
  '24dd5a5c59261ff36e90b3d2e6b3251b4cce20d0591fc88fd9fd488493e01f41ad1f5ecd8e4f21de83fa7cad738cab5bdbebf3446dfc0b7022fd646a98f13944'
  '282151fde4bffd482f96a25deae79e3d1803748c6984f27bf8674402a219f0020da318fb7a2fdfd3c4e4f7c2a4a330c8e5d42af30155f60113c7f62cda3032cb')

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
