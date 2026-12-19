# Maintainer: coxackie <22049642+coxackie@users.noreply.github.com>
pkgbase=tonewood
pkgname=(tonewood tonewood-gtk)
pkgver=0.1.0
pkgrel=1
pkgdesc='Headless PipeWire audio effects engine and controller'
arch=(x86_64)
url='https://github.com/coxackie/tonewood'
license=('GPL-3.0-only')
_pipewire=1:1.6.8
_gtk=('glib2>=2.80' 'gtk4>=1:4.18' 'libadwaita>=1:1.7' cairo pango)
# makepkg checks only global dependencies before building split packages.
depends=(glibc "libpipewire>=$_pipewire" "pipewire>=$_pipewire" "pipewire-audio>=$_pipewire"
         libsndfile 'wireplumber>=0.5.17')
makedepends=(ladspa "${_gtk[@]}")
source=("$url/releases/download/$pkgver/$pkgbase-$pkgver.tar.gz")
sha256sums=('3bb38c11bf72cf0eaf2baf2066514a9b313e8713ba62117be423fd2541254205')

build() {
    make -C "$pkgbase-$pkgver" PREFIX=/usr gui
}

package_tonewood() {
    conflicts=(tonewood-git)
    optdepends=('systemd: Start at Login and optional System Output supervision')
    make -C "$pkgbase-$pkgver" PREFIX=/usr DESTDIR="$pkgdir" install
}

package_tonewood-gtk() {
    pkgdesc='GTK client and optional GNOME Shell top-bar controls for Tonewood'
    depends=("tonewood=$pkgver-$pkgrel" glibc libgcc "${_gtk[@]}" hicolor-icon-theme)
    optdepends=('gnome-shell: top-bar controls for GNOME Shell 51')
    conflicts=(tonewood-gtk-git)
    make -C "$pkgbase-$pkgver" PREFIX=/usr DESTDIR="$pkgdir" install-gui install-gnome
    ln -sf ../tonewood/LICENSE "$pkgdir/usr/share/licenses/tonewood-gtk/LICENSE"
    ln -sf ../../../licenses/tonewood/LICENSE "$pkgdir/usr/share/gnome-shell/extensions/tonewood@local/LICENSE"
}
