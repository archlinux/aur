# Maintainer: aik2 <code at lejun dot site>

pkgname=ttf-kinghwa-oldsong
pkgver=2.002
pkgrel=1
pkgdesc="京華老宋体, a vintage Chinese Song (Ming) typeface revived from the 61-1 letterpress type"
arch=('any')
url="https://zhuanlan.zhihu.com/p/637491623"
license=('LicenseRef-KingHwa-OldSong')
# Upstream only publishes through network drives (Baidu/Quark), which makepkg
# cannot fetch, so use an unmodified copy mirrored on GitHub, pinned to a commit.
# v3.0 exists, but no direct download is known yet.
_commit=e78093f1b03b8f389815453df4edef809b5d286b
source=("KingHwa_OldSong-$pkgver.ttf::https://raw.githubusercontent.com/cntrump/imitation_typeface_fonts/$_commit/%E4%BA%AC%E8%8F%AF%E8%80%81%E5%AE%8B%E4%BD%93v$pkgver.ttf"
    "LICENSE")
sha256sums=('35d92af5ac4e9485e8e7749098e67211da5885d2697d95aea979fe4acd19ee2a'
            'dc8b2db2f5101ee0279ad783da9d4ce03733df9bc5f67f188f68c2c811f8f4da')

package() {
    install -Dm644 "KingHwa_OldSong-$pkgver.ttf" "$pkgdir/usr/share/fonts/TTF/KingHwa_OldSong.ttf"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
