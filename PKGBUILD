# Maintainer: ZilloweZ <zillowez@proton.me>

pkgname='zoi-bin'
_tag="Prod-Release-$pkgver"
pkgver=1.32.1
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

sha512sums_x86_64=('2491c06e06aca3f76f38a9fb0fd7e66f3fbbe69411ad617b52d9020f64e6a715b690f0a382f28b872fa572a9746c5f863b941834e55535a0532fa1638d42eb6b'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  '1338eb44e484816aa03e945edbc40d0ccbc9117c99ebb9e6a8ad53dcb905288d9ecc2282d77f7d27fbb46bb6a67ee930d632757581398b758c7f1175200ce356'
  '368568c70a0831599c67b97168b1fa7e3640a1a65529b64f68c10a9de8ba47770694f5e56be49d9dbc2d51dd7eb6f72a03b6745767ec32d4ebbd55db9f3f06e9'
  '5747d9fadeeca592dd58857432faa69c4b0786ec44f78672c82709aeb77ba9344aa69017db7e4016583d44c263879f2c2ea355c9eb051aa9a6b9d62b321e30f1')
sha512sums_aarch64=('3ab50be7918513d00f6172450ec494b5fc14eff443f0b78a448165e8da72121a1444a472d9670922c857f60f046cef467c944e1c3a9bf0c3a439ac75b5dc7fa2'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  '1338eb44e484816aa03e945edbc40d0ccbc9117c99ebb9e6a8ad53dcb905288d9ecc2282d77f7d27fbb46bb6a67ee930d632757581398b758c7f1175200ce356'
  '368568c70a0831599c67b97168b1fa7e3640a1a65529b64f68c10a9de8ba47770694f5e56be49d9dbc2d51dd7eb6f72a03b6745767ec32d4ebbd55db9f3f06e9'
  '5747d9fadeeca592dd58857432faa69c4b0786ec44f78672c82709aeb77ba9344aa69017db7e4016583d44c263879f2c2ea355c9eb051aa9a6b9d62b321e30f1')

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
