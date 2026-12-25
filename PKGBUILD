# Maintainer: Fermín Olaiz <fermin@olaiz.net>
# Maintainer: David Rankin <drankinatty@gmail.com>
# Contributor: Christian Hesse <mail@eworm.de>
# Contributor: Robin Candau <antiz@archlinux.org>
# Contributor: Maxime Gauduin <alucryd@archlinux.org>
# Contributor: TingPing <tingping@tingping.se>

pkgname=hexchat
pkgver=2.16.2
pkgrel=6
pkgdesc='A popular and easy to use graphical IRC (chat) client'
arch=('x86_64')
url='https://hexchat.github.io/'
license=('GPL-2.0-or-later')
depends=('dbus-glib' 'desktop-file-utils' 'gdk-pixbuf2' 'glib2' 'gtk2'
         'libcanberra' 'openssl' 'pango' 'pciutils')
makedepends=('git' 'glib2-devel' 'intltool' 'iso-codes' 'lua' 'meson' 'perl' 'python-cffi' 'python-setuptools')
optdepends=('enchant: Spell check'
            'iso-codes: Display language names instead of codes'
            'lua: Lua plugin'
            'perl: Perl plugin'
            'python-cffi: Python plugin')
source=("git+https://github.com/hexchat/hexchat.git#tag=v${pkgver}"
        "openssl_ERR_remove_state.patch")
sha256sums=('5d9e457ba10ac756b96561db098bbb2bc7e63de4e1552be570f1b5175eddf313'
            '5a0160afe972fb9bfc3b4e1e509cf81f9fb8e9a9e247db466efd6c9f3e190639')

prepare() {
  cd "$srcdir/$pkgname"
  # update c version from gnu89 to gnu99
  sed -i 's/c_std=gnu89/c_std=gnu99/' meson.build
  # include patch for openssl 4 removal of ERR_remove_state (ERR_STATE is opaque now)
  patch -Np1 -i ../openssl_ERR_remove_state.patch
}

build() {
  arch-meson hexchat build \
    -Dwith-lua='lua' \
    -Dtext-frontend='true'
  ninja -C build
}

package() {
  DESTDIR="${pkgdir}" ninja -C build install
}

# vim: ts=2 sw=2 et:
