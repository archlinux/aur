# Maintainer: Artem Stasyuk <stasyukartem2@gmail.com>

pkgname=ganttproject-bin
pkgver=3.4.3400
pkgrel=5
pkgdesc="Free project scheduling and management tool"
arch=('any')
url="https://www.ganttproject.biz/"
license=('GPL-3.0-or-later')
# The launcher accepts Java 21-25 and the bundled JavaFX is built for 21.
# Use the full JDK 25: Arch's JRE packages omit the jdk.unsupported.desktop
# module that JavaFX's Swing interop (JFXPanel) needs at runtime. The patch
# makes the launcher skip any installed JRE that lacks this module.
depends=('jdk25-openjdk' 'hicolor-icon-theme' 'bash')
provides=('ganttproject')
conflicts=('ganttproject')
source=("https://dl.ganttproject.biz/ganttproject-${pkgver}/ganttproject_${pkgver}-1_all.deb"
        "ganttproject-jdk-module.patch")
sha256sums=('3105108d86852ddd93fb2469b9523c513db758d4e73bf9fe90467e4111b82300'
            '909e5bc7fda0497e498ca4bb8397bd222dc87b47acf8eb2ab2f26e69362a0bc1')
noextract=("ganttproject_${pkgver}-1_all.deb")

package() {
  cd "$srcdir"

  # Unpack the Debian package: the .deb is an ar archive containing data.tar.*
  bsdtar -xf "ganttproject_${pkgver}-1_all.deb"
  bsdtar -xf data.tar.* -C "$pkgdir"

  # Make the launcher skip JREs that lack jdk.unsupported.desktop
  patch -Np1 -d "$pkgdir/usr/share/ganttproject" -i "$srcdir/ganttproject-jdk-module.patch"

  # Debian-only run-mailcap data
  rm -rf "$pkgdir/usr/lib/mime"
  rmdir "$pkgdir/usr/lib" 2>/dev/null || true

  # The Debian postinst creates this symlink; do it at package time instead
  install -d "$pkgdir/usr/bin"
  ln -s /usr/share/ganttproject/ganttproject "$pkgdir/usr/bin/ganttproject"

  # Install the application and MIME icons in the standard hicolor theme
  install -Dm644 \
    "$pkgdir/usr/share/icons/gnome/scalable/mimetypes/application-x-ganttproject.svg" \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/ganttproject.svg"
  install -Dm644 \
    "$pkgdir/usr/share/icons/gnome/scalable/mimetypes/application-x-ganttproject.svg" \
    "$pkgdir/usr/share/icons/hicolor/scalable/mimetypes/application-x-ganttproject.svg"
  install -Dm644 "$pkgdir/usr/share/pixmaps/ganttproject.png" \
    "$pkgdir/usr/share/icons/hicolor/64x64/apps/ganttproject.png"
  rm -rf "$pkgdir/usr/share/icons/gnome"

  # Desktop entry adapted from upstream's launcher
  install -d "$pkgdir/usr/share/applications"
  cat > "$pkgdir/usr/share/applications/ganttproject.desktop" <<'EOF'
[Desktop Entry]
Version=1.0
Type=Application
Name=GanttProject
GenericName=Project Management
Comment=GanttProject is a project scheduling application featuring gantt chart, resource management, calendaring
Exec=/usr/bin/ganttproject %F
Icon=ganttproject
Terminal=false
Categories=Office;ProjectManagement;
MimeType=application/x-ganttproject;
StartupNotify=true
EOF

  # Arch license location
  install -Dm644 "$pkgdir/usr/share/doc/ganttproject/copyright" \
    "$pkgdir/usr/share/licenses/$pkgname/copyright"
}
