# Maintainer: TuroYT <https://github.com/TuroYT>
# Written by the release workflow of https://github.com/TuroYT/rustycrew, from packaging/aur.
# Please propose changes there: the next release replaces this file.

pkgname=rustycrew-desktop-bin
pkgver=0.4.0
pkgrel=1
pkgdesc='Run Claude Code, Codex and other coding agents in a desktop window'
arch=('x86_64' 'aarch64')
url='https://github.com/TuroYT/rustycrew'
license=('MIT')
# The window has the server in it, and does not need rustycrew-bin.
depends=('cairo' 'dbus' 'gdk-pixbuf2' 'git' 'glib2' 'glibc'
         # gst-plugins-good plays the sounds of the window, and the media of a project.
         'gst-plugins-good' 'gtk3' 'hicolor-icon-theme' 'libgcc' 'libsoup3' 'webkit2gtk-4.1')
optdepends=('github-cli: pull requests'
            'gst-libav: play H.264 and AAC'
            'gst-plugins-bad: play more formats')
provides=("rustycrew-desktop=$pkgver")
conflicts=('rustycrew-desktop')
options=('!strip' '!debug')
source=('io.github.turoyt.RustyCrew.desktop' 'io.github.turoyt.RustyCrew.svg')
source_x86_64=("$url/releases/download/v$pkgver/rustycrew-desktop-v$pkgver-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("$url/releases/download/v$pkgver/rustycrew-desktop-v$pkgver-aarch64-unknown-linux-gnu.tar.gz")
sha256sums=('4ad2691d04040ad49820deb96c309a21b1ee2cb3dc7a911e386939ab33818d7d'
            'c5faac8e5a3338dfa160867152c3778b496efa2a258358560b8734012c96d863')
sha256sums_x86_64=('62578491fda37ce9123c3794326dfdafec17b3cfea8ffacfcaa230c99f352b40')
sha256sums_aarch64=('f6cfc3d0d1b859a487653d9f23f15f69a85e0b2c906301f2fa02e281b9c4b9da')

package() {
  install -Dm644 io.github.turoyt.RustyCrew.desktop -t "$pkgdir/usr/share/applications"
  install -Dm644 io.github.turoyt.RustyCrew.svg -t "$pkgdir/usr/share/icons/hicolor/scalable/apps"
  cd "rustycrew-desktop-v$pkgver-$CARCH-unknown-linux-gnu"
  install -Dm755 rustycrew-desktop -t "$pkgdir/usr/bin"
  install -Dm644 LICENSE NOTICE THIRD_PARTY_LICENSES.txt -t "$pkgdir/usr/share/licenses/$pkgname"
}
