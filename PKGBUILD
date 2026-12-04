# Maintainer: ZilloweZ <zillowez@proton.me>

pkgname='zoi-bin'
_tag="Prod-Release-$pkgver"
pkgver=1.29.39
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

sha512sums_x86_64=('b0486b9483a76551760529e2880514db997daff14d6b6d1173d11e017abd9b81edf47d9655ba1740d1d63823aec3a59c5d16c03b5d88d817a663fdf7437dd36b'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  '587c553c45048d752dd5f3ae3567ba9e548eb314c68d282cd2e1239bfe5075b6919516ed4310798acf3a679966e7eb94424451e00b8a626dce45925613d7b1d0'
  '1ef4627b25529cfa51819650fbd4c73992baad6233facdba4ee18eb1c8f7c78aec89c04cc58fbd5c46fddcce733c0e6f2508db995d806258138a0b7b8b094d7c'
  'c8cc94e9f4869c724aa4b5d639fcfceed46bdcef53a47443b439386ee983b5ec345d1de447d492962093252dec92b9ff6d5c941bcc89a000e656b1920c611bf9')
sha512sums_aarch64=('b1327f31fa43d28aa43b70e00a524e725d31f52a085d4bf64c47c55e934186f25752af10e87967fc29eb503cbeabd1fbcedbdd3ded8632435fb4e0600cd82c11'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  '587c553c45048d752dd5f3ae3567ba9e548eb314c68d282cd2e1239bfe5075b6919516ed4310798acf3a679966e7eb94424451e00b8a626dce45925613d7b1d0'
  '1ef4627b25529cfa51819650fbd4c73992baad6233facdba4ee18eb1c8f7c78aec89c04cc58fbd5c46fddcce733c0e6f2508db995d806258138a0b7b8b094d7c'
  'c8cc94e9f4869c724aa4b5d639fcfceed46bdcef53a47443b439386ee983b5ec345d1de447d492962093252dec92b9ff6d5c941bcc89a000e656b1920c611bf9')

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
