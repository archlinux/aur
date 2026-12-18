# Maintainer: ZilloweZ <zillowez@proton.me>

pkgname='zoi-bin'
_tag="Prod-Release-$pkgver"
pkgver=1.37.2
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

sha512sums_x86_64=('86cb7b8b141c6aa6d1a4dbeade75ce3d168b3cea9d6a1efddc8a0750c49fbe6d304e31da56d9fec7beeca2939deacdd866c0228f14d4e223db07e2388e8383d7'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  '054e986827cb0a6cdc6a1815cf5802af3bc472c5cc554ce855d7cba9dc4c184c93cd44487a10f4501ebb6d7845498ef6a52ca4b2fc946148d7237da284f4c7b9'
  'e022453c62ddee378730e8f6aba23eecf3f0bec05011bece68508443afe9963adfceec5eba4a9ed8edcd3d97ba8d08a029efbc970a07dc92406bf53110256d47'
  '2612bf6bed377dd060fdcd36adb82ed350ba2074b161a9b720d3d93bf6b125fd80bd57437d0185278c8be9b999ff82d80a860ecf13f7f78cfd90afad420ada8a')
sha512sums_aarch64=('da58a6d26661000ea9747608bb1981edaf9fec803335f3f5a6e397fd63313f8d8ea1b5ce7f836efec665215a1cc607f1b31b74d653fde347cb810f622013e88a'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  '054e986827cb0a6cdc6a1815cf5802af3bc472c5cc554ce855d7cba9dc4c184c93cd44487a10f4501ebb6d7845498ef6a52ca4b2fc946148d7237da284f4c7b9'
  'e022453c62ddee378730e8f6aba23eecf3f0bec05011bece68508443afe9963adfceec5eba4a9ed8edcd3d97ba8d08a029efbc970a07dc92406bf53110256d47'
  '2612bf6bed377dd060fdcd36adb82ed350ba2074b161a9b720d3d93bf6b125fd80bd57437d0185278c8be9b999ff82d80a860ecf13f7f78cfd90afad420ada8a')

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
