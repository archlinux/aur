# Maintainer: gnacho <hnacho@proton.me>

pkgname=backintime-gnome
pkgver=0.8.0
pkgrel=1
_commit=bd39a43d12ef61c79375c421c24b6d8b5226d8df
pkgdesc="Native GNOME (GTK4 + libadwaita) frontend for Back In Time"
arch=(any)
url="https://github.com/gnacho/backintime-gnome"
license=(GPL-2.0-or-later)
# No version numbers in here: these are read while pacman installs, and
# "with Back In Time 2.0" was wrong in exactly the way #248 was. Gocryptfs
# arrived during 1.x and the engine the AUR ships, 1.7.0, has it.
optdepends=('backintime: D-Bus service helper for udev-based schedules'
            'cronie: cron-based automatic backups'
            'gocryptfs: encrypted profiles, where the engine supports them')
# python-cairo is only an optdepend of python-gobject, and the timeline
# and the progress ring are DrawingAreas that get a cairo.Context: without
# it they stay blank, with the error going to a terminal nobody reads.
# python, glib2 and hicolor-icon-theme all arrive transitively, which is
# why nothing ever broke, and namcap reports every one of them as an error
# anyway: this is pure Python running /usr/bin/python, it imports
# gi.repository.GLib, and it installs into /usr/share/icons/hicolor (#253).
# which: the engine runs that binary while being imported, in
# common/schedule.py, and Arch does not install it by default. Without
# it the import raises and the app opens a window with no engine behind
# it: measured, no profile, no snapshot list, no backup (#260). Upstream
# should be using shutil.which; until then this costs one word.
depends=(backintime-cli gtk4 libadwaita python python-gobject python-cairo glib2
         hicolor-icon-theme which)
makedepends=(gettext)
# Named after the commit, not the version: makepkg reuses a download it
# already has, and under the old name an archive of any commit ever built
# as this version would be found and kept. The checksum caught it every
# time, but "HA FALLADO" on a checksum reads like a corrupted download,
# which is a bad thing to work out while cutting a release.
source=("$pkgname-$_commit.tar.gz::$url/archive/$_commit.tar.gz")
sha256sums=('310fb1d981034480bc0c2b4b2767c812ca75f15d3d69f1f81de75e956b3949a4')

package() {
  cd "$pkgname-$_commit"

  install -dm755 "$pkgdir/usr/lib/$pkgname"
  cp -a bitgnome "$pkgdir/usr/lib/$pkgname/"
  find "$pkgdir/usr/lib/$pkgname" -name '__pycache__' -prune -exec rm -rf {} +

  install -Dm755 backintime-gnome "$pkgdir/usr/bin/backintime-gnome"
  install -Dm644 com.github.bitteam.BackInTimeGNOME.desktop \
    "$pkgdir/usr/share/applications/com.github.bitteam.BackInTimeGNOME.desktop"
  install -Dm644 com.github.bitteam.BackInTimeGNOME.metainfo.xml \
    "$pkgdir/usr/share/metainfo/com.github.bitteam.BackInTimeGNOME.metainfo.xml"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

  install -Dm644 icons/com.github.bitteam.BackInTimeGNOME.svg \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/com.github.bitteam.BackInTimeGNOME.svg"
  install -Dm644 icons/com.github.bitteam.BackInTimeGNOME-128.png \
    "$pkgdir/usr/share/icons/hicolor/128x128/apps/com.github.bitteam.BackInTimeGNOME.png"

  for catalogue in po/*.po; do
    lang=$(basename "$catalogue" .po)
    install -dm755 "$pkgdir/usr/share/locale/$lang/LC_MESSAGES"
    msgfmt --output-file="$pkgdir/usr/share/locale/$lang/LC_MESSAGES/$pkgname.mo" \
      "$catalogue"
  done

  python -m compileall -q -d "/usr/lib/$pkgname" "$pkgdir/usr/lib/$pkgname"
}
