# Maintainer: deeadly at Discord
# Contributor: HeiDumb <https://github.com/HeiDumb>

pkgname=pacmangr-git
_pkgname=pacmangr
pkgver=0.4.r75.g302f0d8
pkgrel=1
epoch=1
pkgdesc='Unified terminal and GTK interface for native package managers (git version)'
arch=('any')
url="https://github.com/HeiDumb/pacmangr"
license=('MIT')
depends=('python' 'python-gobject' 'gtk4' 'polkit')
makedepends=('git')
checkdepends=('git')
optdepends=(
  'yay: AUR package support'
  'paru: alternate AUR package support'
  'pacseek: interactive Arch package lookup'
  'downgrade: Arch package version history and downgrade support'
  'flatpak: Flatpak application support'
  'git: managed Git repository fetching and updates'
  'apt: Debian/Ubuntu package support'
  'snapd: Snap package support'
  'cargo: Rust crate support'
  'npm: Node package support'
  'python-pip: Python package support'
  'python-pipx: Python application support'
  'ruby: gem package support'
  'luarocks: Lua package support'
)
provides=('pacmangr')
conflicts=('pacmangr')
source=("$_pkgname::git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$_pkgname"
  # Upstream's tags aren't always on main, so take the version from the code
  # and append the commit count + hash of HEAD.
  printf '%s.r%s.g%s' \
    "$(sed -n 's/^VERSION = "\(.*\)"$/\1/p' pacmangr_core/constants.py)" \
    "$(git rev-list --count HEAD)" \
    "$(git rev-parse --short=7 HEAD)"
}

check() {
  cd "$_pkgname"
  python -m unittest discover -s tests
}

package() {
  cd "$_pkgname"
  local _libdir="$pkgdir/usr/lib/$_pkgname"

  # The launchers locate their modules via Path(__file__).resolve(), so the
  # code lives in /usr/lib and /usr/bin only gets symlinks.
  install -Dm755 -t "$_libdir" pacmangr pacmangr-gui
  install -Dm644 -t "$_libdir/pacmangr_core" pacmangr_core/*.py
  install -Dm644 -t "$_libdir/pacmangr_gui" pacmangr_gui/*.py
  python -m compileall -q -o 0 -o 1 -s "$pkgdir" \
    "$_libdir/pacmangr_core" "$_libdir/pacmangr_gui"

  install -d "$pkgdir/usr/bin"
  ln -s "/usr/lib/$_pkgname/pacmangr" "$pkgdir/usr/bin/pacmangr"
  ln -s "/usr/lib/$_pkgname/pacmangr-gui" "$pkgdir/usr/bin/pacmangr-gui"

  install -Dm644 -t "$pkgdir/usr/share/applications" io.github.hei.pacmangr.desktop
  install -Dm644 -t "$pkgdir/usr/share/icons/hicolor/512x512/apps" assets/io.github.hei.pacmangr.png
  install -Dm644 -t "$pkgdir/usr/share/$_pkgname/assets" assets/pacmangr-exit.png
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE
  install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname" README.md CHANGELOG.md
}
