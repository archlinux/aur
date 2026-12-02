# Maintainer: arqueon <arqueonautis@gmail.com>
pkgname=dms-shell-plugin-dux-mail
pkgver=0.7.3
pkgrel=1
pkgdesc="Dux Shell bar companion for the Dux Mail desktop app (unread counter, account filter, and Inbox/Starred/Drafts triage)"
arch=('any')
url="https://github.com/arqueon/dux-mail"
license=('GPL-3.0-or-later')
depends=('dux-mail' 'dms-shell')
provides=("dms-shell-plugin-dankmail=$pkgver")
conflicts=('dms-shell-plugin-dankmail<0.5.1')
replaces=('dms-shell-plugin-dankmail<0.5.1')
install=dms-shell-plugin-dux-mail.install
source=("dux-mail-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('e4512f8b6646db9ee6eee0a984ce9ee1bc80890a2dc75d450cd309c47c1cf6f4')

package() {
  cd "dux-mail-$pkgver"
  # DMS discovers packaged plugins here, separately from user-managed copies.
  local plugin_dir=/etc/xdg/quickshell/dms-plugins/dankmailUnread
  install -Dm644 dms-plugin/plugin.json "$pkgdir$plugin_dir/plugin.json"
  install -m644 dms-plugin/*.qml "$pkgdir$plugin_dir/"
  install -dm755 "$pkgdir$plugin_dir/translations"
  install -m644 dms-plugin/translations/*.json "$pkgdir$plugin_dir/translations/"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
