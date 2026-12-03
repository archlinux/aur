# Maintainer: ZilloweZ <zillowez@proton.me>

pkgname='zoi-bin'
_tag="Prod-Release-$pkgver"
pkgver=1.29.33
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

sha512sums_x86_64=('6089942df259adadffa4be2dd9d094bb3dec7c515551973651c8f8717cc0b36d6c9ceebefe4ba968a63e82333135522fb41774d2a77ccba72404803d9b22c6df'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  '26d3841e9c0fcf45883d9b455eff3cb6068c1b350825737cd5cf38069504be5b1722c795fe674832c867cadde89d6c344a8ee2946fc8a28a9da168d4a9fcf2cd'
  'f383a323fb8a8bd163559b3d098d61eb3ab856b414c9b5dcb77eaf665ad985a45e0e5d8811633530fc0bdcad05cc830fe5da198633c6052756e10bf6e4c0bbef'
  '2dff3b8576979cb623e437e37e74d93cae8f0c39e42bc2c7799d1bc500dcabd73a442eeb332c5a21ed559c249b1e95e43f4d6d2bde35796d2e60ce711e3e6ca9')
sha512sums_aarch64=('56b3c5fc87fc634bdb96e1f460c6d26bd32185489b59f684aeac4c0865320d993347f5c9426e597f0b926101ef391661595a5f9f155abab953a12e22c217e01b'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  '26d3841e9c0fcf45883d9b455eff3cb6068c1b350825737cd5cf38069504be5b1722c795fe674832c867cadde89d6c344a8ee2946fc8a28a9da168d4a9fcf2cd'
  'f383a323fb8a8bd163559b3d098d61eb3ab856b414c9b5dcb77eaf665ad985a45e0e5d8811633530fc0bdcad05cc830fe5da198633c6052756e10bf6e4c0bbef'
  '2dff3b8576979cb623e437e37e74d93cae8f0c39e42bc2c7799d1bc500dcabd73a442eeb332c5a21ed559c249b1e95e43f4d6d2bde35796d2e60ce711e3e6ca9')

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
