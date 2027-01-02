# Maintainer: Finn Künstner <finn dot kuenstner at gmail dot com>

pkgname=plasma-tokamak-bin
pkgver=202612312110
pkgrel=1
pkgdesc="Experimental Tokamak session for KDE Plasma, installed side by side in /opt"
arch=('x86_64')
url="https://tokam.ac/"
license=('GPL-2.0-or-later' 'GPL-3.0-or-later' 'LGPL-2.1-or-later' 'LGPL-3.0-or-later' 'MPL-2.0')
depends=(
  'dolphin'
  'flatpak'
  'kcalendarcore'
  'kcontacts'
  'kwin'
  'libatomic'
  'libgit2'
  'libkdcraw'
  'libmpc'
  'libnm'
  'plasma-desktop'
  'plasma-integration'
  'plasma-workspace'
  'purpose'
  'qt6-base'
  'qt6-declarative'
  'qt6-graphs'
  'qt6-networkauth'
  'qt6-quick3d'
  'qt6-webview'
  'qtkeychain-qt6'
  'spectacle'
  'systemsettings'
  'threadweaver'
  'union'
)
makedepends=(
  'cmake'
  'erofs-utils'
  'extra-cmake-modules'
)
optdepends=(
  'bup: versioned backups with Kup'
  'hunspell-en_us: English spell checking in Tokamak Office'
  'hyphen-en: English hyphenation in Tokamak Office'
  'libappimage: AppImage thumbnails in the bundled Dolphin'
  'mythes-en: English thesaurus in Tokamak Office'
  'plasma-nm: network widget and settings'
  'rsync: synchronized backups with Kup'
)
provides=('plasma-tokamak')
conflicts=('plasma-tokamak')
options=('!strip' '!debug' 'emptydirs' 'staticlibs' 'libtool')
install="$pkgname.install"
_image=202612310254
_kitemmodels=539ca32ea9b0c99b22247d9631e75f1ab0785493
_kconfigwidgets=955cc39e191ba2d3d5dcfa63ecd58bb8ff044692
source=("$pkgname-$pkgver.raw::https://download.tokam.ac/updates/v1/files/$pkgver/tokamak-$_image.raw"
        "https://invent.kde.org/frameworks/kitemmodels/-/archive/$_kitemmodels/kitemmodels-$_kitemmodels.tar.gz"
        "https://invent.kde.org/frameworks/kconfigwidgets/-/archive/$_kconfigwidgets/kconfigwidgets-$_kconfigwidgets.tar.gz"
        'plasma-tokamak-qt.hook'
        'plasma-tokamak-qt-check')
sha256sums=('4dfa3d1efcd1f90a8f3268651cc84f9ab865927a3b24cf2554944c652e85f660'
            '8b3cc14062a2d83eddb448661d8677d5c46d88d6c64e9cb25e4babd2cdd0ee6d'
            '2f1f324c0e9471ca353250c3b67c2aaf132e179ed865428baf26725436ab1c2e'
            '106cc0d0dbda83c6e06a0280171b99117d986d05a7a8cd08e315d3e0322ad618'
            'a2d935871479247145c228414e4446150243f841030df14eb6e090fcaaf0df20')

prepare() {
  local kwin=root/opt/tokamak/lib/libkwin.so.6 built_qt host_qt

  msg2 "Extracting the Tokamak image..."
  [[ ! -d root ]] || chmod -R u+w root
  rm -rf root
  fsck.erofs --extract=root --no-preserve-owner --preserve-perms "$pkgname-$pkgver.raw"
  chmod -R u+w,go-w root

  built_qt=$(strings "$kwin" | grep -oP '^Qt_\K6\.\d+$' | head -n1)
  built_qt=$(strings -el "$kwin" | grep -xP "$built_qt\.\d+" | head -n1)
  host_qt=$(pacman -Q qt6-base | grep -oP ' \K\d+\.\d+\.\d+')
  [[ -n $built_qt ]] || { error "Could not read the Qt version of Tokamak"; return 1; }
  msg2 "Qt version: Tokamak %s, system %s" "$built_qt" "$host_qt"
  if [[ $built_qt != "$host_qt" ]]; then
    if [[ -z ${TOKAMAK_IGNORE_QT:-} ]]; then
      error "Qt mismatch, the session would probably not start."
      plainerr "Set TOKAMAK_IGNORE_QT=1 to build anyway."
      return 1
    fi
    warning "Qt mismatch ignored (TOKAMAK_IGNORE_QT is set)."
  fi
  echo "$built_qt" > qt-version
}

build() {
  local lib

  for lib in "kitemmodels-$_kitemmodels" "kconfigwidgets-$_kconfigwidgets"; do
    cmake -B "build-${lib%-*}" -S "$lib" \
      -DCMAKE_BUILD_TYPE=None \
      -DCMAKE_INSTALL_PREFIX=/opt/tokamak \
      -DBUILD_DESIGNERPLUGIN=OFF \
      -DBUILD_PYTHON_BINDINGS=OFF \
      -DBUILD_TESTING=OFF \
      -Wno-dev
    cmake --build "build-${lib%-*}"
    DESTDIR="$srcdir/root" cmake --install "build-${lib%-*}"
  done
}

check() {
  local f out bad=0 prefix="$srcdir/root/opt/tokamak"

  for f in "$prefix"/bin/{kwin_wayland,plasmashell,startplasma-wayland,systemsettings,dolphin,krunner,kded6} \
           "$prefix"/bin/{plasma-systemmonitor,spectacle,merkuro-calendar,plasmastudio,tokamak-office} \
           "$prefix"/lib/lib{kwin,Union}.so.6; do
    [[ -e $f ]] || continue
    out=$(LD_LIBRARY_PATH="$prefix/lib:/usr/lib" ldd -r "$f" 2>&1 |
      grep -E 'not found|undefined symbol' || true)
    [[ -z $out ]] && continue
    bad=1
    warning "Unresolved in %s:" "${f#"$srcdir/root"}"
    echo "$out" >&2
  done
  ((bad)) || msg2 "All core binaries resolve against the installed libraries."
}

package() {
  install -d "$pkgdir/opt"
  cp -a root/opt/tokamak "$pkgdir/opt/tokamak"
  chmod 755 "$pkgdir/opt/tokamak/libexec/tokamak-session"

  install -Dm644 root/usr/share/wayland-sessions/tokamak.desktop \
    -t "$pkgdir/usr/share/wayland-sessions/"
  install -Dm644 root/usr/lib/extension-release.d/extension-release.tokamak \
    -t "$pkgdir/usr/lib/extension-release.d/"

  install -Dm644 qt-version -t "$pkgdir/usr/share/plasma-tokamak/"
  install -Dm644 plasma-tokamak-qt.hook -t "$pkgdir/usr/share/libalpm/hooks/"
  install -Dm755 plasma-tokamak-qt-check -t "$pkgdir/usr/share/libalpm/scripts/"
}
