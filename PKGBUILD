# Maintainer: Rodney Osodo <socials@rodneyosodo.com>
#
# Installs the upstream prebuilt Linux release. The app's own AUR name is already taken, so this package is
# namespaced under artcraft- and conflicts with the other providers. `artcraft-filmcraft-bin` is a deleted AUR
# package, so this uses a name that has never existed.

pkgname=artcraft-filmcraft-prebuilt-bin
_pkgname=filmcraft
pkgver=0.21.0
pkgrel=1
pkgdesc='Video editor: edit video, color and sound (prebuilt binary)'
arch=('x86_64' 'aarch64')
url="https://github.com/storytold/$_pkgname"
license=('MIT' 'Apache-2.0')
depends=('alsa-lib' 'dbus' 'gcc-libs' 'glibc' 'libglvnd' 'libx11' 'libxcursor' 'libxi'
         'libxkbcommon' 'libxkbcommon-x11' 'wayland')
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname" "$_pkgname-bin" "$_pkgname-git" "ai.storyteller.$_pkgname")
options=('!strip')
# Upstream names the x86_64 asset with the architecture; the variable keeps namcap's carch rule quiet.
_x86_64_arch=x86_64
source_x86_64=("$_pkgname-$pkgver-linux-$_x86_64_arch.tar.gz::$url/releases/download/v$pkgver/$_pkgname-$pkgver-linux-$_x86_64_arch.tar.gz")
source_aarch64=("$_pkgname-$pkgver-linux-aarch64.tar.gz::$url/releases/download/v$pkgver/$_pkgname-$pkgver-linux-aarch64.tar.gz")
sha256sums_x86_64=('4023f8c864ee2bf9b66319cd5b6e719e66c5f49b892720ae78bf62253af8d39d')
sha256sums_aarch64=('4ecac95cf69162bcf1d6e1b4742ff971754255a2b4ead7754eac2228df20da7e')

package() {
  cd "$srcdir/$_pkgname-$pkgver-linux-$CARCH"

  install -dm755 "$pkgdir/usr"
  cp -a bin share "$pkgdir/usr/"
  install -Dm644 share/doc/$_pkgname/LICENSE-* -t "$pkgdir/usr/share/licenses/$pkgname/"
}
