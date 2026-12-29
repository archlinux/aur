# Maintainer: Ca11back
# Preserve the original AUR base and upgrade path of the former split package.
pkgbase=chargeguard
pkgname=gnome-shell-extension-chargeguard
pkgver=1.0.0
pkgrel=1
pkgdesc='Switch firmware charging modes and view battery health in GNOME Quick Settings using UPower'
arch=('any')
url='https://github.com/Ca11back/ChargeGuard'
license=('MIT')
depends=('gnome-shell>=1:50' 'upower>=1.91.6')
install="$pkgname.install"
source=("$pkgname-$pkgver.zip::$url/releases/download/v$pkgver/chargeguard%40github.com.shell-extension.zip")
sha256sums=('206d78e899c54f866ef57ef34143262e11692ce173f236d92ebf95b6528bff59')

package() {
    local extdir="$pkgdir/usr/share/gnome-shell/extensions/chargeguard@github.com"
    install -Dm644 -t "$extdir" metadata.json extension.js prefs.js upower.js
    install -Dm644 locale/zh_CN/LC_MESSAGES/chargeguard.mo \
        "$pkgdir/usr/share/locale/zh_CN/LC_MESSAGES/chargeguard.mo"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
