# Maintainer: Jonatan Jonasson <notes@madeingotland.com> https://aur.archlinux.org/account/Notes

pkgname=taskers-bin
pkgver=0.7.0
pkgrel=2
pkgdesc='Agent-first terminal workspace'
arch=('x86_64')
url='https://github.com/OneNoted/taskers'
license=('MIT')
depends=('cairo' 'glib2' 'glibc' 'graphene' 'gtk4' 'hicolor-icon-theme' 'libadwaita' 'libgcc' 'libx11' 'webkitgtk-6.0' 'xz')
optdepends=(
  'niri: focus an existing Taskers window from desktop launches'
  'xdg-desktop-portal-gtk: improve desktop portal support'
)
provides=('taskers')
conflicts=('taskers')
options=('!debug')
source=(
  "$url/releases/download/v$pkgver/taskers-linux-bundle-v$pkgver-x86_64-unknown-linux-gnu.tar.xz"
  'taskers-entrypoint.sh'
  'dev.taskers.app.desktop'
  'taskers.svg'
  'LICENSE'
)

package() {
  install -d "$pkgdir/opt/taskers"
  cp -r bin ghostty terminfo "$pkgdir/opt/taskers"
  for program in taskers taskersctl taskers-terminald; do
    install -Dm755 taskers-entrypoint.sh "$pkgdir/usr/bin/$program"
  done
  install -Dm644 -t "$pkgdir/usr/share/applications" dev.taskers.app.desktop
  install -Dm644 -t "$pkgdir/usr/share/icons/hicolor/scalable/apps" taskers.svg
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE
}
sha256sums=('59f5fa0d56120b659473152d447c8d6a8664684be2572cdeab4fca7322d0d8fc'
            '83c76f0c92d4c1a2f13e70fb1f18da089a01726ecbb2b7a67bae9ad0a677778b'
            '2902765627b7976f589ea4edf50f2468b45900225197b452e70f9bbae4eaa476'
            '019a8646c7b6b93cb375ca012e5e8cf615f2d6b164f404e8b2a99b0d7d1a2936'
            'b0dde23d2f2c9d247848720ae985ef83e40d4eeb6b2b6b662423a1bad390019b')
