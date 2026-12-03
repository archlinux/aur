# Maintainer: czyt <czytcn@gmail.com>

pkgname=lampbean-bin
pkgver=0.7.1
pkgrel=1
pkgdesc="Personal ebook library and reader with local and server libraries"
arch=('x86_64')
url="https://github.com/ca-x/Lampbean"
license=('Apache-2.0')

# The app is written in Rust and draws its window with GTK 4 and WebKitGTK
# 6.0, which it loads when it opens that window. It talks to the session bus
# for its tray icon and for the global shortcuts of the keyboard.
depends=('cairo' 'dbus' 'fontconfig' 'gcc-libs' 'glib2' 'glibc' 'graphene'
         'gtk4' 'harfbuzz' 'hicolor-icon-theme' 'libsoup3' 'pango'
         'webkitgtk-6.0')
optdepends=('xdg-desktop-portal: keyboard shortcuts that work while another program has the focus')
provides=('lampbean')
conflicts=('lampbean')
# The program of the release is already stripped; stripping it again may break it.
options=('!strip' '!debug')

_tarball="Lampbean-${pkgver}-linux-x86_64.tar.gz"

source=("$_tarball::https://github.com/ca-x/Lampbean/releases/download/v${pkgver}/${_tarball}"
        "LICENSE-${pkgver}::https://raw.githubusercontent.com/ca-x/Lampbean/v${pkgver}/LICENSE")
noextract=("$_tarball")
sha256sums=('0f05f036f9a5e4490583b83bb9777b4c3eca366ee072f15c59132e46fa276f5e'
            'c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4')

package() {
  local _appid=io.github.cax.lampbean

  # The release carries the program, the bundle it runs and the files of the
  # desktop in one directory. The program looks for its bundle next to
  # itself, so the two have to stay together. The ownership of the files is
  # not taken from the archive; the package manager owns them.
  install -dm755 "${pkgdir}/usr/lib/lampbean"
  bsdtar --no-same-owner -xf "${srcdir}/${_tarball}" \
    -C "${pkgdir}/usr/lib/lampbean" --strip-components 1

  # The desktop entry of the release starts the program under the name it
  # has there; the installed one is called lampbean.
  install -Dm644 "${pkgdir}/usr/lib/lampbean/${_appid}.desktop" \
    "${pkgdir}/usr/share/applications/${_appid}.desktop"
  sed -i 's/^Exec=Lampbean %U$/Exec=lampbean %F/;s/^Categories=Utility;$/Categories=Office;Viewer;/' \
    "${pkgdir}/usr/share/applications/${_appid}.desktop"
  rm -f "${pkgdir}/usr/lib/lampbean/${_appid}.desktop"

  # The icon of the desktop, and a copy next to the program, which looks for
  # it there when it writes a desktop entry of its own.
  install -Dm644 "${pkgdir}/usr/lib/lampbean/${_appid}.png" \
    "${pkgdir}/usr/share/icons/hicolor/256x256/apps/${_appid}.png"

  # The information about the app that the software centres of the desktop
  # read.
  install -Dm644 "${pkgdir}/usr/lib/lampbean/${_appid}.metainfo.xml" \
    "${pkgdir}/usr/share/metainfo/${_appid}.metainfo.xml"
  rm -f "${pkgdir}/usr/lib/lampbean/${_appid}.metainfo.xml"

  # The command of the program.
  install -dm755 "${pkgdir}/usr/bin"
  ln -s ../lib/lampbean/Lampbean "${pkgdir}/usr/bin/lampbean"

  # The licence of the app.
  install -Dm644 "${srcdir}/LICENSE-${pkgver}" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
