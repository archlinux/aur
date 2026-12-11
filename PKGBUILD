# Maintainer: RshaCuDeVidro
pkgname=larpercord-bin
pkgver=0.8.2
pkgrel=1
pkgdesc='Native Discord client in Zig, with SDL3 and Dear ImGui'
arch=('x86_64')
url='https://github.com/RshaCuDeVidro/larperCord'
license=('GPL-3.0-only')
depends=('fontconfig' 'freetype2' 'glibc' 'libwebp' 'opus' 'zlib')
optdepends=('ffmpeg: play videos inside the app'
            'noto-fonts-emoji: color emoji'
            'noto-fonts-cjk: Japanese, Korean and Chinese text')
provides=('larpercord')
conflicts=('larpercord')
options=('!strip' '!debug')
source=("larpercord-$pkgver::$url/releases/download/v$pkgver/larpercord-linux-x86_64"
        "larpercord-$pkgver.png::https://raw.githubusercontent.com/RshaCuDeVidro/larperCord/v$pkgver/docs/assets/icon-180.png"
        "LICENSE-$pkgver::https://raw.githubusercontent.com/RshaCuDeVidro/larperCord/v$pkgver/LICENSE"
        'dev.larpercord.desktop')
# Filled in at release time from the published files (updpkgsums).
sha256sums=('03aee920dbadc59117b5b2b6ff6eca77b672ac50e29cec042caff8fb3070f3db'
            '115c2cc459d72c0945bbebfc4f15beee66279d0d9bcba23319e7eb59f00cc7c2'
            'fb981668c18a279e285fc4d83fba1e836cc84dd4daa73c9697d3cfd2d8aca6e0'
            '72055dfd886c493eace132db2d18d9363e649025e29b0c88878adee1f5bb41d9')

package() {
    install -Dm755 "larpercord-$pkgver" "$pkgdir/usr/bin/larpercord"
    # Taskbars find the icon through the window's app ID, so it also goes under that name.
    install -Dm644 "larpercord-$pkgver.png" "$pkgdir/usr/share/pixmaps/larpercord.png"
    install -Dm644 "larpercord-$pkgver.png" "$pkgdir/usr/share/pixmaps/dev.larpercord.png"
    install -Dm644 dev.larpercord.desktop "$pkgdir/usr/share/applications/dev.larpercord.desktop"
    install -Dm644 "LICENSE-$pkgver" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
