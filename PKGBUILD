pkgname=samba-util-bin
pkgver=4.6.4
pkgrel=1
pkgdesc="GUI and CLI for managing Samba shares, users and services."
arch=('x86_64')
url="https://github.com/mijocecr/samba-util"
license=('MIT')
provides=('samba-util')
conflicts=('samba-util')

depends=(
  'samba'        # smbd, nmbd, testparm, smbpasswd, pdbedit
  'smbclient'    # smbclient, rpcclient (network discovery)
  'systemd'      # Service control
  'xdg-utils'    # xdg-open (open files and shared resources)
)

optdepends=(
  'cups: printing through Samba'
  'gvfs-smb: file manager integration and mounting of remote shares'
  'cifs-utils: CIFS utilities for manual mounts'
)

options=('!debug' '!strip')

source=("https://github.com/mijocecr/samba-util/releases/download/samba-util_v4.6.4/SAMBA-Util.tar.gz")

sha256sums=('e78c86be08cacfa872738868b3bb47c9d560fd328b42e96ec4a3282e7ee92013')

package() {
  # Create the destination tree under /usr/lib
  install -d "$pkgdir/usr/lib/samba-util"

  # Copy only the application files needed (avoid duplicating the tarball or junk)
  find "$srcdir" -maxdepth 1 ! -name '.' ! -name '..' ! -name '*.tar.gz' -exec cp -r {} "$pkgdir/usr/lib/samba-util/" \;

  # Make sure the main binary is executable
  chmod +x "$pkgdir/usr/lib/samba-util/SAMBA-Util"

  # Create a symlink in /usr/bin for global execution
  install -d "$pkgdir/usr/bin"
  ln -s /usr/lib/samba-util/SAMBA-Util "$pkgdir/usr/bin/samba-util"

  # Install the desktop file and the icon with standard permissions (644)
  install -Dm644 "$srcdir/samba-util.desktop" "$pkgdir/usr/share/applications/samba-util.desktop"
  install -Dm644 "$srcdir/samba-util.png" "$pkgdir/usr/share/pixmaps/samba-util.png"
}
