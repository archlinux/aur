# Maintainer: Sundeep Mediratta <smedius@gmail.com>

_package_mode=extension
_basename='desktop-icons-ng'
_extname="gtk4-${_basename}"
_shellextension='gnome-shell-extension'
_uuid='gtk4-ding@smedius.gitlab.com'

pkgname="${_shellextension}-${_extname}"
pkgver=100.35
pkgrel=1
_pkgver="Gtk4-${pkgver}"
pkgdesc="GTK4 desktop icons extension fork for GNOME Shell 50, 51, with Desktop Widget support"
arch=('any')
url="https://extensions.gnome.org/extension/5263/gtk4-desktop-icons-ng-ding"
license=('GPL3')
backup=('etc/apparmor.d/adw-desktop-icons')
install=adw-ding.install
depends=('gnome-shell>=1:50' 'gnome-shell<1:52' 'file-roller' 'nautilus')
makedepends=('git' 'meson' 'glib2' 'gettext' 'python')
optdepends=(
  'nodejs: build-time JS tooling'
  'webkit: HTML widget support'
)

conflicts=("${_shellextension}-${_basename}" "${_shellextension}-${_basename}-git" "${_shellextension}-desktop-icons")
provides=("${_shellextension}-${_basename}" "${_shellextension}-${_basename}-git" "${_shellextension}-desktop-icons")

if [ "$_package_mode" = app ]; then
  pkgname=app-adw-ding
  url="https://gitlab.com/smedius/desktop-icons-ng"
  pkgdesc="Desktop icons application for Wayland with GNOME Shell 50, 51 integration"
  depends=('gjs' 'gtk4' 'libadwaita' 'gnome-desktop-4' 'gtk4-layer-shell'
           'gnome-autoar' 'gsettings-desktop-schemas' 'nautilus' 'xdg-user-dirs')
  optdepends=(
    'python-gobject: optional Omarchy GTK theme synchronization'
    'file-roller: archive manager'
    'sushi: file previews'
    'webkitgtk-6.0: HTML desktop widgets'
    'libsoup3: widget networking'
    'poppler-glib: fallback PDF thumbnails'
    'zip: ZIP attachments'
    'xdg-utils: email integration'
    'xdg-terminal-exec: terminal integration'
  )
  conflicts+=("${_shellextension}-${_extname}")
else
  conflicts+=('app-adw-ding')
fi

_commit=b85a854740ebecaf23e9bcbc8bd02dfd24748349 # tags/100.35
source=("git+https://gitlab.com/smedius/desktop-icons-ng.git#commit=$_commit")
sha256sums=('SKIP')

pkgver() {
  cd "$srcdir/desktop-icons-ng"
  git describe --tags | sed 's/Gtk4-//;s/-/+/g'
}

build() {
  arch-meson desktop-icons-ng build -Dinstall_mode="$_package_mode"
  meson compile -C build
}

package() {
  meson install -C build --destdir "$pkgdir"
  if [ "$_package_mode" = app ]; then
    python desktop-icons-ng/scripts/stage-app-extension.py "$pkgdir" /usr
  fi
}
