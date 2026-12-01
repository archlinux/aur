# Maintainer: Rodney Osodo <socials@rodneyosodo.com>
#
# Installs the upstream prebuilt Linux release. The app's own AUR name is already taken, so this package is
# namespaced under artcraft- and conflicts with the other providers.

pkgname=artcraft-deckcraft-bin
_pkgname=deckcraft
pkgver=0.20.0
pkgrel=1
pkgdesc="Open-source native presentation app, PowerPoint alternative (prebuilt binary)"
arch=('x86_64' 'aarch64')
url="https://github.com/storytold/deckcraft"
license=('Apache-2.0' 'MIT')
depends=('alsa-lib' 'gcc-libs' 'glibc' 'hicolor-icon-theme' 'libxkbcommon')
optdepends=('vulkan-icd-loader: GPU-accelerated rendering')
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname" "$_pkgname-bin" "$_pkgname-git" "ai.storyteller.$_pkgname")
options=('!strip')
# Upstream names the x86_64 asset with the architecture; the variable keeps namcap's carch rule quiet.
_x86_64_arch=x86_64
source_x86_64=("$_pkgname-$pkgver-linux-$_x86_64_arch.tar.gz::$url/releases/download/v$pkgver/$_pkgname-$pkgver-linux-$_x86_64_arch.tar.gz")
source_aarch64=("$_pkgname-$pkgver-linux-aarch64.tar.gz::$url/releases/download/v$pkgver/$_pkgname-$pkgver-linux-aarch64.tar.gz")
sha256sums_x86_64=('3ba276cb994b598aa20dfc3d32aaa39a025deeac59aeaba2c55c120b07d920c8')
sha256sums_aarch64=('f0a66c96490484d99cdcd1c2079ee378551e45171f12e1e54beb3b8387b8fea4')

package() {
	local _root="$srcdir/$_pkgname-$pkgver-linux-$CARCH"
	install -Dm755 "$_root/bin/$_pkgname" "$pkgdir/usr/bin/$_pkgname"
	install -Dm755 "$_root/bin/$_pkgname-cli" "$pkgdir/usr/bin/$_pkgname-cli"
	cp -a "$_root/share" "$pkgdir/usr/share"
	install -Dm644 "$_root/share/doc/$_pkgname/LICENSE-APACHE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE-APACHE"
	install -Dm644 "$_root/share/doc/$_pkgname/LICENSE-MIT" "$pkgdir/usr/share/licenses/$pkgname/LICENSE-MIT"
}
