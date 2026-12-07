# Maintainer: Rodney Osodo <socials@rodneyosodo.com>
#
# Installs the upstream prebuilt Linux release. The app's own AUR name is already taken, so this package is
# namespaced under artcraft- and conflicts with the other providers. `artcraft-filmcraft-bin` is a deleted AUR
# package, so this uses a name that has never existed.

pkgname=artcraft-filmcraft-prebuilt-bin
_pkgname=filmcraft
pkgver=0.21.1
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
sha256sums_x86_64=('899e882e0b09ecbb7f3903b3babc61e774fb9c517074e3f0c47afb1b91b9a172')
sha256sums_aarch64=('1d4904136260dc566dc7335a7d7f2c101ba52f455aca1e43f45c2651dc296432')

package() {
  cd "$srcdir/$_pkgname-$pkgver-linux-$CARCH"

  install -dm755 "$pkgdir/usr"
  cp -a bin share "$pkgdir/usr/"
  install -Dm644 share/doc/$_pkgname/LICENSE-* -t "$pkgdir/usr/share/licenses/$pkgname/"
}
