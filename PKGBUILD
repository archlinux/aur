# Maintainer: mojyack <mojyack at gmail.com>
pkgname=fcitx5-mikan-git
pkgver=1.7.1_r5f398fb
pkgrel=1
pkgdesc='mikan input method for fcitx5'
arch=('x86_64')
url='https://github.com/mojyack/mikan'
license=('MIT')
depends=('fcitx5')
makedepends=('meson' 'ninja' 'git' 'python')
optdepends=('mikan-additional-dictionary: increases vocabulary')
provides=('mikan-dictionary')
conflicts=('fcitx5-mikan' 'mikan-dictionary')
replaces=('mikan-dictionary-git')
source=("source::git+https://github.com/mojyack/mikan"
        "git+https://github.com/mojyack/submod")
md5sums=('SKIP' 'SKIP')

pkgver() {
    cd source
    printf "%s_r%s" "$(grep -ozP "(?s)^project\('fcitx5-mikan'.*?version : *'\K[\d.]*" meson.build | tr '\0' '\n')" "$(git rev-parse --short HEAD)"
}

prepare() {
    cd source
    ../submod/submod clone
}

build() {
    cd source
    meson setup -Dprefix=/usr -Dlibdir=lib/fcitx5 -Dbuildtype=release release
    ninja -C release
    MIKAN_DICT_COMPILE="$PWD/release/mikan-dict-compile" ./dictionary/build.sh
}

package() {
    cd source
    DESTDIR="${pkgdir}" ninja -C release install
    install -d "${pkgdir}/usr/share/mikan-im"
    cp -r dictionary/dic "${pkgdir}/usr/share/mikan-im/"
}
