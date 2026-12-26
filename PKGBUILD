# Maintainer: ChHsiching <https://aur.archlinux.org/account/ChHsich>
# Prebuilt binary package. Downloads the official .deb from GitHub Releases.
# CI (update-packaging.yml) rewrites pkgver/sha256sums on each release.

pkgname=bongo-cat-todo-bin
pkgver=1.5.0
pkgrel=2
pkgdesc="Tauri 2 desktop pet cat with a todo list and mail notifier (fork of BongoCat, prebuilt binary)"
arch=(x86_64 aarch64)
url="https://github.com/ChHsiching/bongocat-todo"
license=(MIT)
depends=(
  cairo
  gdk-pixbuf2
  glib2
  glibc
  gst-plugins-good
  gtk3
  hicolor-icon-theme
  libappindicator
  libgcc
  libsoup3
  libx11
  libxtst
  systemd-libs
  webkit2gtk-4.1
)
provides=(bongo-cat-todo)
conflicts=(bongo-cat-todo bongo-cat-todo-git)
options=(!debug !strip)

source=("$pkgname-$pkgver-LICENSE::https://raw.githubusercontent.com/ChHsiching/bongocat-todo/v$pkgver/LICENSE")
source_x86_64=("$pkgname-$pkgver-amd64.deb::$url/releases/download/v$pkgver/BongoCat.Todo_${pkgver}_amd64.deb")
source_aarch64=("$pkgname-$pkgver-arm64.deb::$url/releases/download/v$pkgver/BongoCat.Todo_${pkgver}_arm64.deb")
# sha256sums rewritten by CI at release time.
sha256sums=('1a164304cda4e01afc74bed12c93ef7d366958bf596d66477e63d315e42a23ce')
sha256sums_x86_64=('8c570580a4b107eeffba219f2f1cd2cd0fddbdbd37c7856221e8e438b2545775')
sha256sums_aarch64=('36cca01655dc1dad996ceb545e4e7dd16e6b0172c9b76fd2bfe3d30db078adc3')

package() {
  # Preserve the full Tauri layout, including the resources under /usr/lib.
  bsdtar --no-same-owner -xf "$srcdir"/data.tar.* -C "$pkgdir" usr
  find "$pkgdir/usr/lib/BongoCat Todo/assets" -type f -exec chmod 644 {} +
  sed -i -e 's/^Categories=.*/Categories=Utility;/' -e '/^Comment=BongoCat Todo$/d' \
    "$pkgdir/usr/share/applications/BongoCat Todo.desktop"
  install -Dm644 "$srcdir/$pkgname-$pkgver-LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
