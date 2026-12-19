# Maintainer: Nocifer <apmichalopoulos at gmail dot com>
# Contributor: eduardosm

pkgname=subtitleedit
pkgver=5.5.0
pkgrel=1
pkgdesc='An advanced subtitle editor and converter'
arch=('x86_64' 'aarch64')
url='https://www.nikse.dk/subtitleedit'
license=('MIT')
optdepends=('ffmpeg: video support & waveform extraction'
            'mpv: video support'
            'libvlc: video support')
conflicts=('libHarfBuzzSharp.so'
           'libSkiaSharp.so')
options=('!strip')
source=('subtitleedit.desktop'
        'subtitleedit.png')
source_x86_64=("SubtitleEdit-Linux-x64-${pkgver}.tar.gz::https://github.com/SubtitleEdit/subtitleedit/releases/download/v${pkgver}/SubtitleEdit-Linux-x64.tar.gz")
source_aarch64=("SubtitleEdit-Linux-ARM64-${pkgver}.tar.gz::https://github.com/SubtitleEdit/subtitleedit/releases/download/v${pkgver}/SubtitleEdit-Linux-ARM64.tar.gz")
b2sums=('bbeafd804a2d0ad6de03886771ecafbf3ebaa6ad86f449f2609c413114f898370102d1303135db0e21d04ca2612d40055c8f4de2458fc4a907f709e84940133b'
        'eefd5090791d860aa17f209ccf1d277b6e394af12bce07ecdebae5782b53cd9721c6d53e8034c038c0bdce5ffd09ba0c954aa90aa9cd9fbcffc1558d1010dc26')
b2sums_x86_64=('caa7a88fd09af2a9c385ad3871f3302ced7ae02c68fb9cf9bb7bbe256cddebeb4ed4ba74414bbab804d0ad8d1f28476bfd97eee4115acdde9b5337dd25123d62')
b2sums_aarch64=('1b1cbbcf4c250a29f6c7836667f253f794e9f5d08644c277f1315b54cb3cd9f400ae782a2d34d2a94220c6fd9cd83cb0383f1a98dc85e86bfcadf700c0a283ab')

package() {
    install -Dm755 SubtitleEdit "${pkgdir}"/usr/bin/subtitleedit

    install -Dm755 -t "${pkgdir}"/usr/lib libHarfBuzzSharp.so libSkiaSharp.so

    install -Dm644 -t "${pkgdir}"/usr/share/applications subtitleedit.desktop
    install -Dm644 -t "${pkgdir}"/usr/share/pixmaps subtitleedit.png

    install -Dm644 -t "${pkgdir}"/usr/share/licenses/subtitleedit LICENSE
}
