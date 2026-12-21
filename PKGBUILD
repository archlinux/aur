# Maintainer: rellit <https://github.com/rellit>
#
# Quelle des AUR-Pakets franko-bin: das Linux-tar.gz eines GitHub-Releases.
# .github/workflows/publish.yml veröffentlicht es nach jedem Release mit packaging/aur/publish.sh,
# das pkgver, pkgrel und die Prüfsummen setzt. Änderungen am Paket hier, nicht im AUR.
# packaging/fill-manifests.sh füllt die Platzhalter zusätzlich für das Artefakt „manifests“.

pkgname=franko-bin
_name=franko
pkgver=0.10.2
pkgrel=1
pkgdesc='Lean, fast IMAP mail client (prebuilt)'
arch=('x86_64' 'aarch64')
url='https://franko-mail.org/'
# Franko ist MIT; die Lizenzen der einkompilierten Crates stehen in THIRD-PARTY-LICENSES.html
# und im Dialog „Über Franko“.
license=('MIT')
# Gelinkt sind nur glibc, libgcc und fontconfig; X11, Wayland, xkbcommon, D-Bus (Schlüsselbund)
# und Vulkan lädt das Programm zur Laufzeit.
depends=(
  'dbus'
  'fontconfig'
  'gcc-libs'
  'glibc'
  'hicolor-icon-theme'
  'libx11'
  'libxcursor'
  'libxi'
  'libxkbcommon'
  'libxkbcommon-x11'
  'wayland'
)
optdepends=(
  'vulkan-icd-loader: GPU rendering (software rendering otherwise)'
  'gnome-keyring: store passwords in a keyring (or another Secret Service such as KWallet)'
  'hunspell: spell checking'
  'hunspell-de: German dictionary for spell checking'
  'hunspell-en_us: English dictionary for spell checking'
)
provides=("$_name")
conflicts=("$_name")
options=('!debug' '!strip')
source_x86_64=("https://github.com/rellit/franko/releases/download/v$pkgver/$_name-$pkgver-linux-x86_64.tar.gz")
source_aarch64=("https://github.com/rellit/franko/releases/download/v$pkgver/$_name-$pkgver-linux-aarch64.tar.gz")
sha256sums_x86_64=('785b8d2fe677f577c696fb6d29d2c21cae5ba375daae7e30cbbbb43141850d6d')
sha256sums_aarch64=('5a6a66ee0168acadacff75f46a43f1fb621de09ee8bcea4beda5e462be0be837')

package() {
  cd "$_name-$pkgver-linux-$CARCH"
  install -Dm755 "bin/$_name" "$pkgdir/usr/bin/$_name"
  # Starter, Symbole (hicolor) und AppStream-Metainfo.
  cp -r share "$pkgdir/usr/"
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE THIRD-PARTY-LICENSES.html
}
