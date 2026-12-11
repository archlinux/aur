# Maintainer: Bernardo Gomes <bernardopg@users.noreply.github.com>
pkgname=wingdrive-nightly
pkgver=3.14.1
pkgrel=1
pkgdesc='WingDrive desktop file manager, every release including alpha, beta and rc'
arch=('x86_64')
url='https://wingdrive.org'
license=('Apache-2.0' 'GPL-3.0-only')
depends=('glibc' 'libgcc' 'glib2' 'gtk3' 'webkit2gtk-4.1' 'libsoup3' 'cairo' 'gdk-pixbuf2' 'dbus' 'libheif' 'libva' 'xdg-utils' 'libayatana-appindicator' 'bubblewrap')
optdepends=('python: adapters from the store (Obsidian, GitHub and others)'
            'gst-plugins-good: audio and video playback in previews'
            'gvfs: network locations (SFTP, FTP, WebDAV) in the sidebar'
            'gvfs-mtp: Android phones over MTP'
            'gvfs-smb: Windows and Samba shares'
            'gvfs-gphoto2: cameras'
            'ffmpeg: video thumbnails in folders that are not indexed'
            'poppler: PDF thumbnails in folders that are not indexed')
provides=('wingdrive')
conflicts=('wingdrive' 'wingdrive-bin')
options=('!strip' '!debug')
_upstream_version=3.14.1
source=("WingDrive-3.14.1-x86_64.AppImage::https://github.com/bernardopg/wingdrive/releases/download/v${_upstream_version}/WingDrive-3.14.1-x86_64.AppImage"
        "LICENSE::https://github.com/bernardopg/wingdrive/releases/download/v${_upstream_version}/LICENSE")
sha256sums=('9cd62a14c2c9c057bec329bd47b50b34ea5c04bfc270f28b4492166838054705' '57b9dfbad7aaae518f06685835124ca850c722aceef664feaf6a05144b0e7ae8')

# The AppImage carries an Ubuntu GTK/WebKit stack. Loading it next to Arch's
# libraries breaks host tools (gdbus) and crashes WebKit on exit, so only the
# FFmpeg build the daemon links against is kept; everything else comes from
# the system.
_bundled_libs='libavcodec.so.* libavfilter.so.* libavformat.so.* libavutil.so.* libpostproc.so.* libswresample.so.* libswscale.so.*'

prepare() {
  chmod +x "WingDrive-3.14.1-x86_64.AppImage"
  "./WingDrive-3.14.1-x86_64.AppImage" --appimage-extract > /dev/null
  find squashfs-root -type d -exec chmod 755 {} +
}

package() {
  local app="$pkgdir/opt/wingdrive"
  install -Dm755 squashfs-root/usr/bin/WingDrive "$app/usr/bin/WingDrive"
  install -Dm755 squashfs-root/usr/bin/wing-daemon "$app/usr/bin/wing-daemon"
  install -Dm755 squashfs-root/usr/bin/wing "$app/usr/bin/wing"
  install -d "$app/usr/lib"
  cp -a squashfs-root/usr/lib/WingDrive "$app/usr/lib/"
  (cd squashfs-root/usr/lib && cp -a $_bundled_libs "$app/usr/lib/")
  # PDF thumbnails dlopen pdfium from <bin>/../lib/wingdrive, which ldd never sees.
  install -Dm644 squashfs-root/usr/lib/wingdrive/libpdfium.so "$app/usr/lib/wingdrive/libpdfium.so"

  local missing
  missing="$(ldd "$app/usr/bin/WingDrive" "$app/usr/bin/wing-daemon" "$app/usr/bin/wing" "$app"/usr/lib/*.so.* | grep 'not found' | sort -u || true)"
  if [[ -n "$missing" ]]; then
    printf 'Unresolved libraries:
%s
' "$missing" >&2
    return 1
  fi

  install -d "$pkgdir/usr/bin"
  ln -s /opt/wingdrive/usr/bin/WingDrive "$pkgdir/usr/bin/wingdrive"
  # The CLI finds wing-daemon next to its resolved path, so a symlink works.
  ln -s /opt/wingdrive/usr/bin/wing "$pkgdir/usr/bin/wing"
  install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/wingdrive.desktop" <<'DESKTOP'
[Desktop Entry]
Type=Application
Name=WingDrive
GenericName=File Manager
Comment=Browse, organize and sync your files
Exec=wingdrive %U
TryExec=wingdrive
Icon=WingDrive
Terminal=false
StartupWMClass=WingDrive
Categories=System;FileTools;FileManager;
Keywords=files;folders;file manager;explorer;browser;
MimeType=inode/directory;application/x-wingdrive-memory;
X-GNOME-UsesNotifications=true
DESKTOP
  # No D-Bus activation file for org.freedesktop.FileManager1: the name
  # belongs to the user's default file manager. WingDrive claims it at runtime
  # only when it is the default for inode/directory (filemanager1.rs).
  # The FileChooser portal backend (DESK-051). The portal only uses it once
  # the Settings switch names it in portals.conf, so installing it changes
  # nothing by itself; activation starts WingDrive in the tray for a request.
  install -Dm644 /dev/stdin "$pkgdir/usr/share/xdg-desktop-portal/portals/wingdrive.portal" <<'PORTAL'
[portal]
DBusName=org.freedesktop.impl.portal.desktop.wingdrive
Interfaces=org.freedesktop.impl.portal.FileChooser;
PORTAL
  install -Dm644 /dev/stdin "$pkgdir/usr/share/dbus-1/services/org.freedesktop.impl.portal.desktop.wingdrive.service" <<'SERVICE'
[D-BUS Service]
Name=org.freedesktop.impl.portal.desktop.wingdrive
Exec=/usr/bin/wingdrive --hidden
SERVICE
  if [[ -d squashfs-root/usr/share/icons ]]; then
    install -d "$pkgdir/usr/share/icons"
    cp -a squashfs-root/usr/share/icons/. "$pkgdir/usr/share/icons/"
  fi
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 squashfs-root/usr/lib/WingDrive/NOTICE "$pkgdir/usr/share/licenses/$pkgname/NOTICE"
  install -Dm644 squashfs-root/usr/lib/WingDrive/CREDITS.md "$pkgdir/usr/share/licenses/$pkgname/CREDITS.md"
  cp -a squashfs-root/usr/lib/WingDrive/licenses/. "$pkgdir/usr/share/licenses/$pkgname/"
}
