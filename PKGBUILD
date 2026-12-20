# Maintainer: Nico <niconotnicko at gmail dot com>

pkgname=yolocam-linux-bin
_pkgname=yolocam-linux
pkgver=0.2.0
pkgrel=1
pkgdesc='Native controls, live preview and firmware updates for the YoloLiv YoloCam S3 (prebuilt binary)'
arch=('x86_64')
url='https://github.com/rwfresh/yolocam-linux'
license=('GPL-3.0-or-later')
# The GUI loads its display libraries at runtime (dlopen), so namcap cannot
# detect them: X11 or Wayland, xkbcommon and EGL/OpenGL through libglvnd.
depends=(
  'glibc'
  'hicolor-icon-theme'
  'libgcc'
  'libglvnd'
  'libx11'
  'libxcursor'
  'libxi'
  'libxkbcommon'
  'libxkbcommon-x11'
  'wayland'
)
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
# Upstream ships an already stripped binary.
options=('!debug' '!strip')
source_x86_64=("$url/releases/download/v$pkgver/$_pkgname-$pkgver-linux-x86_64.tar.gz")
sha256sums_x86_64=('f05fd883761d740c4bcc0668eb8e167ca3416cf1265fae9511feafd579de55f6')

package() {
  cd "$_pkgname-$pkgver-linux-$CARCH"
  install -Dm755 "$_pkgname" -t "$pkgdir/usr/bin/"
  install -Dm644 "packaging/$_pkgname.desktop" -t "$pkgdir/usr/share/applications/"
  install -Dm644 "packaging/$_pkgname.svg" -t "$pkgdir/usr/share/icons/hicolor/scalable/apps/"

  install -Dm644 README.md docs/* -t "$pkgdir/usr/share/doc/$pkgname/"

  # Upstream asks binary distributions to keep these notices.
  install -Dm644 NOTICE THIRD_PARTY_NOTICES.md -t "$pkgdir/usr/share/licenses/$pkgname/"
  install -Dm644 packaging/licenses/* -t "$pkgdir/usr/share/licenses/$pkgname/third-party/"
}
