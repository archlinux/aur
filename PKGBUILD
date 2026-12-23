# Maintainer: Nguyen Ky <nhktmdzhg at google mail dot com>
pkgname=yuzufox-git
_pkgname=YuzuFox
pkgver=162.0.2.r2.ga657909
pkgrel=1
pkgdesc='Fast, clean Firefox configuration with uBlock Origin and without ads, telemetry, and AI features'
arch=('any')
license=('MIT')
url="https://github.com/KabosuNeko/YuzuFox"
depends=('firefox')
provides=('firefox-settings')
conflicts=('firefox-settings')
replaces=('firefox-settings')
backup=('etc/firefox/policies/policies.json'
        'etc/firefox/defaults/pref/yuzu.js')
source=("git+https://github.com/KabosuNeko/YuzuFox.git")
sha256sums=('SKIP')

pkgver() {
    cd "$srcdir/$_pkgname"
    git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

package() {
    cd "$srcdir/$_pkgname"
    install -Dm644 policies.json "$pkgdir/etc/firefox/policies/policies.json"
    install -Dm644 yuzu.js "$pkgdir/etc/firefox/defaults/pref/yuzu.js"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
