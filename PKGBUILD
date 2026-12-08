# Maintainer: DreamMaoMao <maoopzopaasnmakslpo@gmail.com>

pkgname=fcitx5-smart-phrase-addon
pkgver=0.1.0
pkgrel=1
pkgdesc="External Fcitx5 addon that learns corrected two-character pinyin phrases"
arch=(x86_64)
url="https://github.com/fcitx/fcitx5"
license=(LGPL-2.1-or-later)
depends=(fcitx5 libime)
optdepends=('fcitx5-chinese-addons: pinyin integration')
makedepends=(boost meson ninja)
options=(!lto)
_source_dir="/home/wrq/deskenv/master/fcitx5-smart-phrase-addon"

build() {
  meson setup "${srcdir}/build" "${_source_dir}" \
    --prefix=/usr
  meson compile -C "${srcdir}/build"
}

check() {
  meson test -C "${srcdir}/build" --print-errorlogs
}

package() {
  DESTDIR="${pkgdir}" meson install -C "${srcdir}/build"
}
