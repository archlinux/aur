# Maintainer: aik2 <aik2mlj@gmail.com>
# Contributor: spider-mario <spidermario@free.fr>
pkgname=mini-audicle
pkgver=1.5.5.9
pkgrel=1
pkgdesc='Integrated Development + Performance Environment for ChucK'
arch=('x86_64')
url="https://github.com/ccrma/miniAudicle"
license=('GPL')
groups=('multimedia' 'pro-audio')
depends=('qt6-base' 'qscintilla-qt6' 'libsndfile'
    # Uncomment one of the following three lines depending on the backend that you
    # want. Also uncomment the corresponding make target in build() below.
    # Default: PulseAudio
    #        'libpulse'
    #        'alsa-lib'
    'jack'
)
makedepends=('git')
optdepends=('chuck: for documentation and command line interface')
source=("git+https://github.com/ccrma/miniAudicle.git#tag=chuck-$pkgver"
    'miniAudicle.desktop')
sha256sums=('fb5557122b92d98a287a00b410dda7e373f4f03bd40f49990769ad0935894723'
            '3b78ff8420a6ed644a6963591491b2ab20c3f613fb03114a7c9044ded8ebd6f0')

prepare() {
    cd miniAudicle/src
    git submodule init
    # upstream .gitmodules uses an SSH URL for chump, which fails without SSH keys
    git config submodule.src/chump.url https://github.com/ccrma/chump.git
    git submodule update --init --recursive --depth=1
}

build() {
    cd miniAudicle/src
    export QMAKE=qmake6
    export QT_SELECT=qt6
    make linux-jack
    #		linux-pulse
    #		linux-alsa
}

package() {
    install -Dm644 miniAudicle.desktop "$pkgdir"/usr/share/applications/miniAudicle.desktop

    cd miniAudicle/src
    install -Dm755 miniAudicle "$pkgdir"/usr/bin/miniAudicle
    install -Dm644 qt/icon/miniAudicle.png "$pkgdir"/usr/share/pixmaps/miniAudicle.png
}
