# Maintainer: Pakrohk <https://github.com/pakrohk>

pkgname=nova-client-bin
_pkgname=nova-client
_appid=online.novaproxy.nova_client
# Use the distribution's Xray instead of the bundled copy. The bundled binary is
# stock Xray-core and Nova only runs it for xhttp. Set to 0 to ship the bundled one.
_system_xray=1
# Upstream tag 1.34.5-build329 maps to pkgver 1.34.5.b329 (pkgver may not contain
# a dash). Builds are tagged after the release they belong to, so they sort above it.
pkgver=1.34.5.b329
_tag=1.34.5-build329
pkgrel=1
pkgdesc='Nova Client, a Flutter proxy/VPN client built on sing-box, Xray, Psiphon, MasterDNS and WARP'
arch=('x86_64')
url='https://github.com/IRNova/Nova-Client'
# Nova itself: MIT. psiphon-linux-amd64: GPL-3.0 (license file ships in the tarball).
# MasterDNS: MIT. The tarball ships no license file for sing-box or Xray; review before submitting.
license=('MIT' 'GPL-3.0-only')
# Everything the GUI links against comes from the Arch repos, and every library
# it links directly is listed (namcap: "implicitly satisfied"). libglvnd covers the
# OpenGL/EGL/GLES the engine loads at run time (upstream RUNTIME-REQUIREMENTS.txt).
# What stays bundled has no Arch package or is tied to this exact build: the Flutter
# engine and plugins, libaether, libcronet, the Nova fork of sing-box, psiphon, masterdns.
depends=('glibc' 'libgcc' 'libstdc++'
         'gtk3' 'glib2' 'cairo' 'pango' 'harfbuzz' 'fontconfig' 'libepoxy'
         'at-spi2-core' 'gdk-pixbuf2' 'hicolor-icon-theme'
         'libglvnd' 'libsecret'
         'libayatana-appindicator' 'libayatana-indicator' 'ayatana-ido' 'libdbusmenu-glib')
if (( _system_xray )); then
  depends+=('xray')
fi
optdepends=('polkit: full-device (TUN) mode, started through pkexec'
            'gnome-shell-extension-appindicator: system tray icon on GNOME')
provides=("$_pkgname")
conflicts=("$_pkgname")
makedepends=('patchelf')
# Prebuilt Go/Rust/Flutter binaries: automatic stripping stays off (it could break
# the Dart snapshot); files that ship with symbols are stripped by hand in package().
options=('!strip' '!debug')
noextract=("$_pkgname-$pkgver.tar.gz")
source=("$_pkgname-$pkgver.tar.gz::$url/releases/download/v$_tag/Nova-Linux.tar.gz"
        'LICENSE'
        "$_appid.desktop")
sha256sums=('0230c9aa17cda73fc47d4448c7505ebb4c299e8d24ec2e5719bbafa8abb6fe50'
            'c99c6d75494458d52a049db0898c204eaa525346da1a8e13b260fb369f344ad0'
            '35064b2026f8d7ffa4eedfdbae22ee593c5399af53043548fd1338a412e5f296')

package() {
  local dest="$pkgdir/usr/lib/$_pkgname" f rpath

  # The app finds its cores and libaether.so next to its own executable and
  # resolves everything relative to it, so the tree stays together in one
  # private directory under /usr/lib.
  install -dm755 "$dest"
  bsdtar -xf "$srcdir/$_pkgname-$pkgver.tar.gz" -C "$dest" --no-same-owner

  # Upstream's per-user shortcut installer would shadow the system desktop entry.
  rm -f "$dest/install-desktop.py" "$dest/DESKTOP-LAUNCHER.txt"

  # Upstream CI leaked its build directory into the plugins' RUNPATH (namcap:
  # "Insecure RUNPATH"). The plugins only need libflutter_linux_gtk.so, which
  # sits next to them, so point RUNPATH at their own directory.
  for f in "$dest"/lib/*.so; do
    rpath=$(patchelf --print-rpath "$f")   # fails loudly if patchelf is missing
    case "$rpath" in
      /home/*) patchelf --set-rpath '$ORIGIN' "$f" ;;
    esac
  done

  # namcap: "unstripped" ELF files. Strip whatever upstream shipped with symbols,
  # but never the Dart AOT snapshot or the Flutter engine. Detecting symbols
  # instead of listing files keeps this working when upstream adds or drops libs.
  while IFS= read -r -d '' f; do
    case "${f##*/}" in libapp.so|libflutter_linux_gtk.so) continue ;; esac
    if readelf -S "$f" 2>/dev/null | grep -q '\.symtab'; then
      strip --strip-unneeded "$f"
    fi
  done < <(find "$dest" -type f \( -name '*.so' -o -perm -u+x \) -print0)

  # The app looks for xray-linux-amd64 next to itself; point that name at the
  # packaged Xray so it is updated through pacman.
  if (( _system_xray )); then
    ln -sf /usr/bin/xray "$dest/xray-linux-amd64"
  fi

  install -dm755 "$pkgdir/usr/bin"
  ln -s "/usr/lib/$_pkgname/nova_client" "$pkgdir/usr/bin/$_pkgname"

  # Desktop file and icons are named after the GTK application id, as upstream's
  # own installer does, so Wayland compositors and the tray match them.
  install -Dm644 "$srcdir/$_appid.desktop" "$pkgdir/usr/share/applications/$_appid.desktop"
  install -Dm644 "$dest/data/flutter_assets/assets/brand/nova-app-icon.svg" \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/$_appid.svg"
  install -Dm644 "$dest/nova-app-icon.png" \
    "$pkgdir/usr/share/icons/hicolor/256x256/apps/$_appid.png"

  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "$dest/LICENSE-psiphon.txt" "$pkgdir/usr/share/licenses/$pkgname/LICENSE-psiphon.txt"
  install -Dm644 "$dest/LICENSE-masterdns.txt" "$pkgdir/usr/share/licenses/$pkgname/LICENSE-masterdns.txt"
}
