# Maintainer: Christian Hesse <mail@eworm.de>

pkgbase=vis-git
pkgname=(vis-git vis-lexers-git)
pkgver=0.9.r551.g4f482fe5
pkgrel=1
pkgdesc='modern, legacy free, simple yet efficient vim-like editor - git checkout'
arch=('i686' 'x86_64')
url='https://github.com/martanne/vis#vis-a-vim-like-text-editor'
depends=(
  'acl' 'libacl.so'
  'bash'
  'file'
  'glibc'
  'lua' #'liblua.so'
  'ncurses' 'libncursesw.so'
  'tre' #'libtre.so'
)
optdepends=('wl-clipboard: wayland clipboard support'
            'xclip: X11 clipboard support'
            'xsel: X11 clipboard support')
makedepends=('git')
checkdepends=('vim' 'lua-lpeg')
license=('custom:ISC')
source=('git+https://github.com/martanne/vis.git')
sha256sums=('SKIP')


pkgver() {
  cd vis/

  git describe | sed 's|^v||; s|-|.r|; s|-|.|'
}

build() {
  cd vis/

  ./configure \
    --prefix=/usr

  make
}

check() {
  cd vis/

  make -C test/
}

package_vis-git() {
  optdepends=('wl-clipboard: wayland clipboard support'
              'xclip: X11 clipboard support'
              'xsel: X11 clipboard support'
              'vis-lexers-git: syntax highlighting')
  backup=('etc/vis/visrc.lua')
  conflicts=('vis')
  provides=('vis')

  cd vis/

  make DESTDIR="${pkgdir}" install

  # move for vis-lexers, but keep 'lexer.lua'!
  mkdir "${srcdir}"/lexers/
  find "${pkgdir}"/usr/share/vis/lexers/ -type f -not -name lexer.lua -print0 | \
    xargs -0 mv -t "${srcdir}"/lexers/

  install -D -m0644 lua/visrc.lua "${pkgdir}"/etc/vis/visrc.lua

  install -D -m0644 'LICENSE' "${pkgdir}/usr/share/licenses/vis/LICENSE"
}

package_vis-lexers-git() {
  pkgdesc='syntax highlighting for vis editor'
  depends=('vis-git' 'lua-lpeg')

  install -d -m0755 "${pkgdir}"/usr/share/vis/
  mv "${srcdir}"/lexers/ "${pkgdir}"/usr/share/vis/
}
