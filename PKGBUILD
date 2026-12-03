# Maintainer: ZilloweZ <zillowez@proton.me>

pkgname='zoi-bin'
_tag="Prod-Release-$pkgver"
pkgver=1.29.32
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

sha512sums_x86_64=('02646250343d2b4fe8f346d5807d0ea3faa71cc531140e91d51f809919273c3b4a71c1b92164a3a602163f1b00295321fa38152379f28d153e24abafa3486b5d'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  '4458d46585bd6a719a47af72dd4b6b5980a65ae7bba3f9f6f9991e39c4b4361464cc4255d8e5702936216df225bcf66af5a713d730892caf2ef2b005866fdaa6'
  'f383a323fb8a8bd163559b3d098d61eb3ab856b414c9b5dcb77eaf665ad985a45e0e5d8811633530fc0bdcad05cc830fe5da198633c6052756e10bf6e4c0bbef'
  '2dff3b8576979cb623e437e37e74d93cae8f0c39e42bc2c7799d1bc500dcabd73a442eeb332c5a21ed559c249b1e95e43f4d6d2bde35796d2e60ce711e3e6ca9')
sha512sums_aarch64=('078a01424caab27a75f9e31f62973d3a4131cb42d590d4e53bd801bde0867a8dcad92c47061dbe3da8d2dbe59de1bdb4053f3cecc8c5b4a7686a132195e68229'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  '4458d46585bd6a719a47af72dd4b6b5980a65ae7bba3f9f6f9991e39c4b4361464cc4255d8e5702936216df225bcf66af5a713d730892caf2ef2b005866fdaa6'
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
