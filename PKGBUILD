# Maintainer: czyt <czytcn@gmail.com>

pkgname=platypus-db-bin
pkgver=0.6.13
pkgrel=1
pkgdesc="Fast, lightweight SQL client for PostgreSQL, MySQL, SQL Server, SQLite, DuckDB and more, with an MCP server for AI agents"
arch=('x86_64')
url="https://github.com/platypus-labs/platypus-db"
license=('AGPL-3.0-or-later')

# The app is written in Rust and draws its window with WebKitGTK, which it
# loads when it opens that window. Its command line is the library list of
# the program itself; the tray icon is loaded from AppIndicator when it is
# there, without which the app asks to install it rather than breaking.
depends=('ca-certificates' 'cairo' 'dbus' 'gdk-pixbuf2' 'glibc' 'glib2'
         'gtk3' 'hicolor-icon-theme' 'krb5' 'libgcc' 'libsoup3'
         'libayatana-appindicator' 'webkit2gtk-4.1')
provides=('platypus-db')
conflicts=('platypus-db' 'platypusdb-bin')
# The program of the release is already stripped; stripping it again may break it.
options=('!strip' '!debug')

_deb_x86_64="PlatypusDB_${pkgver}_amd64.deb"

source_x86_64=("${_deb_x86_64}::https://github.com/platypus-labs/platypus-db/releases/download/v${pkgver}/${_deb_x86_64}")
source=("LICENSE-${pkgver}::https://raw.githubusercontent.com/platypus-labs/platypus-db/v${pkgver}/LICENSE")
noextract=("${_deb_x86_64}")
sha256sums=('0d96a4ff68ad6d4b6f1f30f713b18d5184912ba8dd389f86aa7710db079abcb0')
sha256sums_x86_64=('81862e0e5bd38310775c91d036b560c660bcd6f832bdfd0bd0d1e48b2e407dc4')

package() {
  local _deb_var="_deb_${CARCH}"
  local _deb="${!_deb_var}"

  # Do not assume a compression for the payload of the Debian package: look
  # the member up instead.
  local _data_member
  _data_member=$(bsdtar -tf "${srcdir}/${_deb}" | sed -n '/^data\.tar\./{p;q;}')
  [[ -n "$_data_member" ]] || { echo "the deb has no data archive" >&2; return 1; }

  # The Debian package already puts the program, its desktop entry and its
  # icons where the desktop of Arch Linux looks for them.
  bsdtar -xOf "${srcdir}/${_deb}" "$_data_member" |
    bsdtar --no-same-owner -xf - -C "${pkgdir}" || return 1

  # The app reads the name of its package manager from a file next to the
  # program. With that file it announces a new version but leaves the update
  # to the package manager, instead of replacing files the package manager
  # owns.
  install -dm755 "${pkgdir}/usr/share/platypusdb"
  echo AUR > "${pkgdir}/usr/share/platypusdb/package-manager"

  # The licence of the app.
  install -Dm644 "${srcdir}/LICENSE-${pkgver}" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
