# Maintainer:neuro_filtered@outlook.com
pkgname=macrohard-todo-bin
pkgver=0.2.3
pkgrel=1
pkgdesc="MacroHard Todo - a local-first task manager"
arch=("x86_64")
url="https://github.com/lei-ctyh/MacroHardTodo"
license=('MIT')
source_x86_64=(
    "$url/releases/download/v${pkgver}/MacroHard.Todo_${pkgver}_amd64.deb"
    "license::https://raw.githubusercontent.com/lei-ctyh/MacroHardTodo/refs/heads/master/LICENSE"
    )
sha256sums_x86_64=(
    '6c507c4a6a710b58cb401b26c0f70e961838773192aea19a808c7557cde45119'
    '0573f213a04e9aa91c2f54f708ee2e7cfb1a7d311a40fef6aeb4bbd2c28e5a3b'
    )
depends=(
    'glibc' 'libgcc' 'cairo' 'dbus' 'gdk-pixbuf2' 'glib2' 'gtk3'
    'hicolor-icon-theme' 'libappindicator-gtk3'
    'libsoup3' 'webkit2gtk-4.1')
options=('!debug')
package() {
  bsdtar -xf data.tar.gz -C "${pkgdir}/"
  sed -i 's/^Categories=$/Categories=Office;ProjectManagement;/' "${pkgdir}/usr/share/applications/MacroHard Todo.desktop"
  install -Dm644 license "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  }
