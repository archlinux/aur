# Maintainer: ZilloweZ <zillowez@proton.me>

pkgname='zoi-bin'
_tag="Prod-Release-$pkgver"
pkgver=1.29.43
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

sha512sums_x86_64=('dd767cbae2bca52ccca5e631bf007c256eb58b27c8fe4346a07505348dbf98711d642f9e02fc59406c942cdfc715424c50f96593dba57f8942b76ca77a06bf9d'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  '1864fd374c981e0b0dd472cdc8d4044215eae929fd1ff4578d35c58d71bae8bde9635268ae3e8f41c6361ba8030c3748ee25e556583acaaade6e3baf44a670f6'
  '2dd87e7a61600c8562fe66ccd36e4a342597c71bc787aacbaf4cb2b8290bff1e7ef889674e6d9a4d46fd4f5d5a3a61e2a16af089b8593d3528c8972d01fc3bcc'
  'e66e02f3a620253a248fb56f0061631a9aafc8d0809b184d5be0f47927de6050b2362cd37a3a73b7a263bed96f6514bf9315f12a81ea0e3606714a771538146b')
sha512sums_aarch64=('b08230f08eea47ab357e56bfc50d12d97ca49ccc605acf5611c9667b06d4b4c440468e98e33e9be2c7ebf96aa9fe917af7856dce05d55885a3d842b79d6178f0'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  '1864fd374c981e0b0dd472cdc8d4044215eae929fd1ff4578d35c58d71bae8bde9635268ae3e8f41c6361ba8030c3748ee25e556583acaaade6e3baf44a670f6'
  '2dd87e7a61600c8562fe66ccd36e4a342597c71bc787aacbaf4cb2b8290bff1e7ef889674e6d9a4d46fd4f5d5a3a61e2a16af089b8593d3528c8972d01fc3bcc'
  'e66e02f3a620253a248fb56f0061631a9aafc8d0809b184d5be0f47927de6050b2362cd37a3a73b7a263bed96f6514bf9315f12a81ea0e3606714a771538146b')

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
