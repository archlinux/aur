# Maintainer: ZilloweZ <zillowez@proton.me>

pkgname='zoi-bin'
_tag="Prod-Release-$pkgver"
pkgver=1.29.42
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

sha512sums_x86_64=('a190d930e04c3a94431a9fce908d523a1e0671206640f89cfe5b97b6ae1466a198d9b4eef9f65b7746378d8b69e649f749fc3a7369ef8443345296089802ea1b'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  '73b1f44d44085cf4453aa7b8d311f32f4522f38f3854c4c47d1709ad6c1e3e383e2e1a46e7f98a5c703e9034c7a025f7091941adf9d60a6e5a4bfa0da1b534dc'
  '73765e2472bc7af8724d5dc89bf67a77976e24a58d2386f93551fc8ce82cd44b5f75dfbba985553a0bfb02300fc890f5fa07f62824ac7f61f1daac8b3759f8d5'
  'f9bf99e7f49b5a5ff1f612e0f31aa779dc6e5f30926acf7139f0d79dcf367bb1d4ef95b61eb193c3246bd0821adf977c3191d021bfb29b9f8ba5540b9452f0c9')
sha512sums_aarch64=('7f9e71e0c65cba69cc644f635ec4663594d5cb489bc94f0a431d66488138f7e33944bdcf9c7533c0cd3ba7d841c38123a5494839c560ee842b9d276b6235ee08'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  '73b1f44d44085cf4453aa7b8d311f32f4522f38f3854c4c47d1709ad6c1e3e383e2e1a46e7f98a5c703e9034c7a025f7091941adf9d60a6e5a4bfa0da1b534dc'
  '73765e2472bc7af8724d5dc89bf67a77976e24a58d2386f93551fc8ce82cd44b5f75dfbba985553a0bfb02300fc890f5fa07f62824ac7f61f1daac8b3759f8d5'
  'f9bf99e7f49b5a5ff1f612e0f31aa779dc6e5f30926acf7139f0d79dcf367bb1d4ef95b61eb193c3246bd0821adf977c3191d021bfb29b9f8ba5540b9452f0c9')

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
