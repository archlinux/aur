# Maintainer: ZilloweZ <zillowez@proton.me>

pkgname='zoi-bin'
_tag="Prod-Release-$pkgver"
pkgver=1.29.30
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

sha512sums_x86_64=('a94f2a8b10730a01c192dd62ced95bde3f8fb06ed2f4bcaac9a4eecd9121df21db3b7537048a03c1c4b86cf20c94a24831bc8faaeef788b7dcfb7ad8be8cc70f'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  '11de3dcf589666b77f9e4fc94285efcc3f05925b19cd6057c1dfa22b8f8db6d55033e3f0194896df0ffcf9c0a9e96bb12c2307ee5c8c1bca3c27fc31e0edb8bb'
  'd6ede93e98e416d31273f779aeb110d8fc89a7589c8a87ca1de6883a1e61a65ec84a5351a4f4bcda190d538d188d2befe4896d3ed07531b9384e25ae9cb2a317'
  '91974450750c48a7d6732afffc0ec451a18b0c4451b4716efa0d0c9bb12bac2e360646711aee79424782463288ff2c74f1aa669244fd91afd754ff76d643ebdf')
sha512sums_aarch64=('5ca093499bfae4d7b841b8bb7d2176e2c02a7177fd420802d8f046a8255e63c2eb3ee97dcbe1cb4320a331322645beeb87ea2dc8c9962bb6ba4674f797b48afb'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  '11de3dcf589666b77f9e4fc94285efcc3f05925b19cd6057c1dfa22b8f8db6d55033e3f0194896df0ffcf9c0a9e96bb12c2307ee5c8c1bca3c27fc31e0edb8bb'
  'd6ede93e98e416d31273f779aeb110d8fc89a7589c8a87ca1de6883a1e61a65ec84a5351a4f4bcda190d538d188d2befe4896d3ed07531b9384e25ae9cb2a317'
  '91974450750c48a7d6732afffc0ec451a18b0c4451b4716efa0d0c9bb12bac2e360646711aee79424782463288ff2c74f1aa669244fd91afd754ff76d643ebdf')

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
