# Upstream: Files by Files Community (https://github.com/files-community/Files); this is the unofficial Creel fork (called LinuxFiles before).
# Developer: Creel contributors (fork of Files by Files Community)
# Maintainer: MemerGamer <kovacsbalinthunor13@gmail.com>
# Binary package: repackages the self-contained release tarball built by .github/workflows/package-linux.yml.
# Regenerate checksums and .SRCINFO for a release with scripts/linux/gen-aur.sh.
pkgname=creel-bin
_pkgname=creel
_tag=0.1.0-alpha18
pkgver=0.1.0alpha18
pkgrel=1
pkgdesc='Modern file manager, unofficial Linux port of Files by the Files Community (was LinuxFiles), prebuilt binaries'
arch=('x86_64')
url='https://github.com/MemerGamer/Creel'
license=('MIT')
# The runtime is bundled; these are the native libraries Skia/Uno load at runtime.
depends=('fontconfig' 'freetype2' 'libx11' 'libxcursor' 'libxrandr' 'libxi' 'libxext' 'wayland' 'libxkbcommon' 'libglvnd' 'mesa' 'glib2' 'hicolor-icon-theme')
optdepends=('polkit: authenticated root actions'
            'gvfs: network and MTP locations'
            'udisks2: mount and eject drives'
            'libsecret: saved network credentials (Secret Service provider)'
            'gnome-disk-utility: format and manage drives'
            'mpv: audio and video playback in the preview pane'
            'webkit2gtk-4.1: rendered HTML previews')
provides=("$_pkgname")
# linuxfiles-bin from 0.1.0alpha18 on is an empty package that depends on this one.
conflicts=("$_pkgname" 'linuxfiles' 'linuxfiles-bin<0.1.0alpha18')
replaces=('linuxfiles-bin')
options=('!strip' '!debug')  # stripping breaks the self-contained .NET binaries
_base="$url/releases/download/linux-v$_tag"
source=("$pkgname-$pkgver.tar.gz::$_base/creel-linux-x64.tar.gz"
        "$pkgname-packaging-$pkgver.tar.gz::$_base/creel-packaging.tar.gz")
noextract=("$pkgname-$pkgver.tar.gz" "$pkgname-packaging-$pkgver.tar.gz")
sha256sums=('26a431244991470f663ba46c9193c93c5e64b89a7489ec3b3eb88137621d19ec' 'cb043fa920fa3c6d709b8addedcb6e723d83038249f3ab3f8b8e7ab6ac81cbf4')

prepare() {
  mkdir -p app packaging
  bsdtar -xf "$pkgname-$pkgver.tar.gz" -C app --strip-components=1
  bsdtar -xf "$pkgname-packaging-$pkgver.tar.gz" -C packaging
}

package() {
  local id=io.github.memergamer.Creel

  install -dm755 "$pkgdir/usr/lib/$_pkgname"
  cp -a app/. "$pkgdir/usr/lib/$_pkgname/"
  install -Dm755 app/elevation-helper/files-elevation-helper "$pkgdir/usr/lib/creel/files-elevation-helper"
  rm -rf "$pkgdir/usr/lib/$_pkgname/elevation-helper"
  install -Dm644 packaging/linux/io.github.memergamer.Creel.root-actions.policy \
    "$pkgdir/usr/share/polkit-1/actions/io.github.memergamer.Creel.root-actions.policy"
  # The launcher finds /usr/lib/creel/Files.dll on its own.
  install -Dm755 packaging/linux/creel "$pkgdir/usr/bin/creel"
  ln -s creel "$pkgdir/usr/bin/files"  # the earlier command

  # Off by default: the portal only uses it when portals.conf selects it (docs/linux-port/file-chooser-portal.md).
  install -Dm644 packaging/linux/creel.portal "$pkgdir/usr/share/xdg-desktop-portal/portals/creel.portal"
  install -Dm644 packaging/linux/org.freedesktop.impl.portal.desktop.creel.service \
    "$pkgdir/usr/share/dbus-1/services/org.freedesktop.impl.portal.desktop.creel.service"

  install -Dm644 "packaging/linux/$id.desktop" "$pkgdir/usr/share/applications/$id.desktop"
  # Hidden entries under the earlier name, LinuxFiles: file associations, pinned launchers and portals.conf keep working.
  install -Dm644 packaging/linux/compat/io.github.memergamer.LinuxFiles.desktop \
    "$pkgdir/usr/share/applications/io.github.memergamer.LinuxFiles.desktop"
  install -Dm644 packaging/linux/compat/linuxfiles.portal "$pkgdir/usr/share/xdg-desktop-portal/portals/linuxfiles.portal"
  install -Dm644 "packaging/linux/$id.metainfo.xml" "$pkgdir/usr/share/metainfo/$id.metainfo.xml"
  for s in 16 24 32 48 64 128 256 512; do
    install -Dm644 "packaging/linux/icons/hicolor/${s}x${s}/apps/$id.png" \
      "$pkgdir/usr/share/icons/hicolor/${s}x${s}/apps/$id.png"
  done
  install -Dm644 packaging/LICENSE-MIT "$pkgdir/usr/share/licenses/$pkgname/LICENSE-MIT"
}

# This checked-in template is intentionally not consumable by makepkg.
if [[ " ${sha256sums[*]} " == *UNGENERATED* ]]; then
  printf '%s\n' 'Generate a checksum-pinned recipe with scripts/linux/gen-aur.sh before building.' >&2
  return 1 2>/dev/null || exit 1
fi
