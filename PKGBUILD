# Maintainer: Finn Künstner <finn dot kuenstner at gmail dot com>

pkgname=plasma-tokamak-bin
pkgver=202612270254
pkgrel=1
pkgdesc="Experimental Tokamak session for KDE Plasma, installed side by side in /opt (from the Tokamak ISO)"
arch=('x86_64')
url="https://nicco.love/tokamak/"
license=('GPL-2.0-or-later' 'GPL-3.0-or-later' 'LGPL-2.1-or-later' 'LGPL-3.0-or-later')
depends=(
  'dolphin'
  'kwin'
  'libkdcraw'
  'libmpc'
  'plasma-desktop'
  'plasma-integration'
  'plasma-workspace'
  'purpose'
  'qt6-base'
  'qt6-declarative'
  'qt6-webview'
  'systemsettings'
  'threadweaver'
  'union'
)
makedepends=('erofs-utils')
optdepends=(
  'libappimage: AppImage thumbnails in the bundled Dolphin'
)
provides=('plasma-tokamak')
conflicts=('plasma-tokamak')
options=('!strip' '!debug' 'emptydirs' 'staticlibs' 'libtool')
install="$pkgname.install"
_iso="tokamak-kde-linux_$pkgver.iso"
source=("https://pub-839752acc89245aba416d6ab3ea4aa2d.r2.dev/$_iso"
        'plasma-tokamak-qt.hook'
        'plasma-tokamak-qt-check')
noextract=("$_iso")
sha256sums=('acd24db14d88531b5c8efc8baf75631edd00131dce49175aff8c1595c3fd3fb1'
            '106cc0d0dbda83c6e06a0280171b99117d986d05a7a8cd08e315d3e0322ad618'
            'a2d935871479247145c228414e4446150243f841030df14eb6e090fcaaf0df20')

_partition_offset() {
  local start label
  while read -r start label; do
    [[ $label == *"$1"* ]] || continue
    [[ -n ${2:-} && $label == *"$2"* ]] && continue
    echo $((start * 512))
    return 0
  done < <(partx --raw --noheadings --output START,NAME "$_iso")
  error "Partition '%s' not found in %s" "$1" "$_iso"
  return 1
}

prepare() {
  local base ext iso_qt host_qt

  base=$(_partition_offset KDELinuxLive KDELinuxLiveExt)
  ext=$(_partition_offset KDELinuxLiveExt)

  iso_qt=$(dump.erofs --offset="$base" --ls --path=/usr/lib "$_iso" |
    grep -oP 'libQt6Core\.so\.\K6\.\d+\.\d+' | head -n1)
  host_qt=$(pacman -Q qt6-base | grep -oP ' \K\d+\.\d+\.\d+')
  [[ -n $iso_qt ]] || { error "Could not read the Qt version of the ISO"; return 1; }
  msg2 "Qt version: ISO %s, system %s" "$iso_qt" "$host_qt"
  if [[ $iso_qt != "$host_qt" ]]; then
    if [[ -z ${TOKAMAK_IGNORE_QT:-} ]]; then
      error "Qt mismatch, the session would probably not start."
      plainerr "Set TOKAMAK_IGNORE_QT=1 to build anyway."
      return 1
    fi
    warning "Qt mismatch ignored (TOKAMAK_IGNORE_QT is set)."
  fi
  echo "$iso_qt" > qt-version

  msg2 "Extracting the Tokamak image..."
  dump.erofs --offset="$ext" --cat --path=/usr/share/tokamak/tokamak.raw \
    "$_iso" > tokamak.raw
  [[ ! -d root ]] || chmod -R u+w root
  rm -rf root
  fsck.erofs --extract=root --no-preserve-owner --preserve-perms tokamak.raw
  chmod -R u+w root
  rm tokamak.raw
}

check() {
  local f out bad=0 prefix="$srcdir/root/opt/tokamak"

  for f in "$prefix"/bin/{kwin_wayland,plasmashell,startplasma-wayland,systemsettings,dolphin,krunner,kded6} \
           "$prefix"/lib/lib{kwin,Union}.so.6; do
    [[ -e $f ]] || continue
    out=$(LD_LIBRARY_PATH="$prefix/lib" ldd -r "$f" 2>&1 |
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

  install -Dm644 qt-version -t "$pkgdir/usr/share/plasma-tokamak/"
  install -Dm644 plasma-tokamak-qt.hook -t "$pkgdir/usr/share/libalpm/hooks/"
  install -Dm755 plasma-tokamak-qt-check -t "$pkgdir/usr/share/libalpm/scripts/"
}
