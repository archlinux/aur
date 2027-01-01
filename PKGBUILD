# Maintainer: Carlos Prieto Ortiz <prietus@live.com>

pkgname=hasklets
pkgver=0.1.18.0
pkgrel=1
pkgdesc='Desktop widgets for Wayland (weather, system, media, music servers, disks, processes, calendar, journal, backups, batteries, clock) in Haskell'
url='https://github.com/prietus/hasklets'
arch=('x86_64' 'aarch64')
license=('BSD-3-Clause')
depends=('gtk4' 'gtk4-layer-shell' 'cairo' 'pango' 'gdk-pixbuf2' 'glib2'
         'gobject-introspection-runtime' 'gmp' 'libffi')
optdepends=('curl: weather, calendars and cover art served over HTTP'
            'evolution-data-server: the calendars of GNOME Calendar'
            'inter-font: the font of most themes'
            'systemd: the journal widget, and the earbuds in the batteries widget'
            'upower: the batteries widget'
            'bluez-utils: AirPods and Beats in the batteries widget')
# hasklets is a plain program, nothing is compiled against it at run time,
# and Arch has no packages of the GTK 4 bindings it uses (gi-gtk4,
# gi-gtk4-layer-shell). So the Haskell libraries come from Hackage and are
# linked statically (ghc-static); only the C libraries are shared.
makedepends=('ghc' 'ghc-static' 'cabal-install' 'gobject-introspection')
# The C parts of the libraries end up in archives that GHC links, without LTO.
options=('!lto')
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('969191e960bd7925cf71f50f62a1a21f9cfe113e61bb67ef61357e7d497617b4')

# Arch's haskell-* packages (cabal-install itself depends on some) are
# registered in GHC's global package database, so cabal would pick them
# instead of building its own. But they are shared objects only and cannot
# be linked statically ("There are files missing in the random package").
# So every library that does not come with GHC itself is built from source.
_cabal_build() {
  local conf name constraints=()
  for conf in "$(ghc --print-libdir)"/package.conf.d/*.conf; do
    case $(pacman -Qoq "$conf" 2>/dev/null) in
      ghc|ghc-libs|ghc-static) continue ;;
    esac
    name=$(sed -n 's/^name: *//p' "$conf")
    [[ -n $name ]] && constraints+=("--constraint=any.$name source")
  done

  # Arch's GHC links with gold (`ghc --info`), and cabal hands that choice to
  # the configure scripts of the libraries (network...) together with
  # makepkg's LDFLAGS, which are written for the default linker: the test
  # program does not link and configure stops with "C compiler cannot create
  # executables". Those LDFLAGS are not needed, GHC does the real linking.
  unset LDFLAGS
  # Where binutils no longer ships gold, the default linker stands in for it.
  if [[ $(ghc --info) == *-fuse-ld=gold* ]] && ! command -v ld.gold >/dev/null; then
    mkdir -p "$srcdir/ld"
    ln -sf "$(command -v ld.bfd || command -v ld)" "$srcdir/ld/ld.gold"
    export PATH="$srcdir/ld:$PATH"
  fi

  cabal build "${constraints[@]}" "$@"
}

prepare() {
  cd $pkgname-$pkgver
  export CABAL_DIR="$srcdir/cabal"
  cabal update
  _cabal_build --only-download
}

build() {
  cd $pkgname-$pkgver
  export CABAL_DIR="$srcdir/cabal"
  _cabal_build --ghc-option=-optl-Wl\,-z\,relro\,-z\,now
}

package() {
  cd $pkgname-$pkgver
  export CABAL_DIR="$srcdir/cabal"
  install -Dm755 "$(cabal list-bin exe:hasklets)" "$pkgdir/usr/bin/hasklets"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
