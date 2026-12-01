# Maintainer: ZilloweZ <zillowez@proton.me>

pkgname='zoi-bin'
_tag="Prod-Release-$pkgver"
pkgver=1.29.31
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

sha512sums_x86_64=('e7c0023f630ee6900332cc071aa5999152c271de67eae46dfaf4ee7dbea0ba7260c6a2d09a81ea1eb00c40bc83305b829157fab48ab36894237cf0788bf54ab7'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  'c58a5f17babcb3abd325a53c102fce84630ce8152ce8021aca6f7a67d8d088a2929bac6be1a648df907bba5aaa5d13d7e36eaaef527bcc8d3b17cf0a676b54f4'
  'cd1eb9d790b3c1700cb00ed737d2d4e352d26d134d633ce2c3a00655795c92a3c65f593a5ba4389512d72bbe7d0dd4165d5daec3aa6e31929f8966f397414df7'
  '1134c25d27b6f717c140d60046aefc6dcae678680bb4239ff70c2e9755354bd00b6d05ba5989f2fba1f00543b3b8d81fcb4f65485535fdde87b4e2a412d4d09e')
sha512sums_aarch64=('888831909d754f4016c94d0b383a727a5ed2c0f24943bdbde211385868cd8ceba21a5fe877a5767b3319b3ad88b1ab35fae07dcd61c9bc4fe1279370e4d41e8c'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  'c58a5f17babcb3abd325a53c102fce84630ce8152ce8021aca6f7a67d8d088a2929bac6be1a648df907bba5aaa5d13d7e36eaaef527bcc8d3b17cf0a676b54f4'
  'cd1eb9d790b3c1700cb00ed737d2d4e352d26d134d633ce2c3a00655795c92a3c65f593a5ba4389512d72bbe7d0dd4165d5daec3aa6e31929f8966f397414df7'
  '1134c25d27b6f717c140d60046aefc6dcae678680bb4239ff70c2e9755354bd00b6d05ba5989f2fba1f00543b3b8d81fcb4f65485535fdde87b4e2a412d4d09e')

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
