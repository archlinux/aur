# Maintainer: Mark Wagie <mark dot wagie at proton dot me>
pkgname=gnome-shell-extension-rounded-window-corners-native
pkgver=51.4
pkgrel=1
pkgdesc="GNOME Shell extension that rounds every window to match libadwaita, using your live GTK theme."
arch=('any')
url="https://github.com/ztrahmet/rounded-window-corners"
license=('GPL-3.0-or-later')
depends=('gnome-shell')
makedepends=(
  'git'
  'jq'
)
optdepends=(
  'adw-gtk-theme: Make GTK 3 apps match libadwaita'
  'gnome-shell-extension-legacy-theme-auto-switcher: Make GTK 3 apps match libadwaita'
)
provides=('gnome-shell-extension-rounded-window-corners')
conflicts=('gnome-shell-extension-rounded-window-corners')
source=("git+https://github.com/ztrahmet/rounded-window-corners.git#tag=v$pkgver")
sha256sums=('5292e8b0b55cc4777bad1d29cac3d556ab99d379b048dc837730d9257b5951f9')

build() {
  cd rounded-window-corners
  gnome-extensions pack \
    --extra-source=lib/ \
    --extra-source=prefs/ \
    --extra-source=tools \
    --force
}

package() {
  cd rounded-window-corners
  _uuid=$(jq -r .uuid metadata.json)

  install -d "$pkgdir/usr/share/gnome-shell/extensions/${_uuid}"
  bsdtar -xvf "${_uuid}.shell-extension.zip" -C \
    "$pkgdir/usr/share/gnome-shell/extensions/${_uuid}/" --no-same-owner

  mv -v "$pkgdir/usr/share/gnome-shell/extensions/${_uuid}/locale" "$pkgdir/usr/share"

  install -Dvm644 schemas/*.gschema.xml -t "$pkgdir/usr/share/glib-2.0/schemas/"
  rm -rfv "$pkgdir/usr/share/gnome-shell/extensions/${_uuid}/schemas"
}
