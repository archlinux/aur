# Maintainer: ZilloweZ <zillowez@proton.me>

pkgname='zoi-bin'
_tag="Prod-Release-$pkgver"
pkgver=1.36.1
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

sha512sums_x86_64=('f7a08a321bb34531f39c7ef2988c11f50766c3b2bd2dafbec6aa5389405fbd36579cd94e00b3a57a4788ad52d01f3a0b3a334c703968529411531ecd945558e7'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  'dd9eec78a2f3a378117b4a7650d6f7299c8acb9e9644fd78a60fb632b9574266ecf00d8db5e69b7a87a99c46fb832fa4c1b559621fe4149dc994126181a28314'
  'db8e6e23d33cdb806c755761305e4f1835e72d04f003509eedf76d2d41664e8726f13f818a75163ead6569e1ffee65cba500466ab6b19495d30ccde6befaa647'
  '414fb7b30644f84d74d4d7aa6278544b97437db999dd34dc7a7e5c5951548e99c0a47162dd69cb1770d1127532fd737b855e30a020fade1b25c67999110b7dd9')
sha512sums_aarch64=('a31806265b7c516be8bc54a9bdff412df31e36af84fda6eeda9bfa658059b7edbd8d4ae8f3f0bf86bd3077d13d055e7253f54362bc76ea9067774aa2fb4f347a'
  'e2cca3fc757382874694b00e85372aa114ef6f6196d767ba445b4499f170ef6589e3aab60d41615bdc1a74596a1f0f6b148a934b19b69e639de1fddf6dd2b2ea'
  'dd9eec78a2f3a378117b4a7650d6f7299c8acb9e9644fd78a60fb632b9574266ecf00d8db5e69b7a87a99c46fb832fa4c1b559621fe4149dc994126181a28314'
  'db8e6e23d33cdb806c755761305e4f1835e72d04f003509eedf76d2d41664e8726f13f818a75163ead6569e1ffee65cba500466ab6b19495d30ccde6befaa647'
  '414fb7b30644f84d74d4d7aa6278544b97437db999dd34dc7a7e5c5951548e99c0a47162dd69cb1770d1127532fd737b855e30a020fade1b25c67999110b7dd9')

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
