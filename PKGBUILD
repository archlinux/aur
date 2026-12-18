# Maintainer: zsh-ncursed <zsh.ncursed@gmail.com>

# pkgver and sha256sums are filled in by .github/workflows/aur.yml for each release tag.
# The binary is built from this tree by the release workflow on GitHub Actions
# (currently: GTK4 desktop frontend = 0.6.0 lineage, movo-core = fresh from upstream).
pkgname=movo-gtk-bin
pkgver=0.7.2.gtk1
pkgrel=1
pkgdesc='Wayland client for HDRezka, GTK4 edition (works on X11 and Wayland); prebuilt'
arch=('x86_64')
url='https://github.com/zsh-ncursed/movo-gtk'
license=('GPL-3.0-only')
depends=('gtk4' 'libadwaita' 'glib2' 'gettext' 'hicolor-icon-theme' 'gcc-libs' 'glibc')
optdepends=(
  'mpv: play streams in an external player'
  'vulkan-icd-loader: client-side rendering on Wayland'
)
conflicts=('movo' 'movo-bin')
provides=('movo')
# shortcut: release asset name bakes in the x86_64 arch and the gtkN revision, as our
# release flow always publishes rev 1 of each core version.
source=("movo-gtk-$pkgver-x86_64.tar.zst::https://github.com/zsh-ncursed/movo-gtk/releases/download/v$pkgver/movo-gtk-$pkgver-x86_64.tar.zst")
sha256sums=('e8e2e17bbdc373541bd168f639edb20a8eeca36bdafd7562b3ef6cb4bab2f468')

package() {
  # The asset is a /usr-prefixed tarball of the built app; unpack it as-is.
  bsdtar -xf "movo-gtk-$pkgver-x86_64.tar.zst" -C "$pkgdir" usr
}
