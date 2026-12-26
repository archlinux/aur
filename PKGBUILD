# Maintainer: shorin <2433516202@qq.com>
pkgname=thunar-smart-actions-git
pkgver=r20.8499403
pkgrel=1
pkgdesc="Context-aware Thunar actions for clipboard images, symlinks, file conversion and custom scripts"
arch=('x86_64' 'aarch64')
url="https://github.com/SHORiN-KiWATA/thunar-smart-actions"
license=('GPL-3.0-or-later')

depends=('thunar' 'gtk3' 'glib2' 'glibc' 'bash' 'coreutils' 'python-pillow' 'wl-clipboard' 'librsvg' 'xxhash' 'imagemagick' 'libnotify')
optdepends=('foot: Terminal and media actions' 'kitty: Terminal and media actions' 'xdg-terminal-exec: Alternative terminal launcher'
            'shorin-contrib-git: Video, media information and ownership tools'
            'ffmpeg: Media processing' 'polkit: Ownership prompt' 'code: Open folders in VS Code')
makedepends=('git')
provides=('thunar-smart-actions')
conflicts=('thunar-smart-actions')
options=('!debug')

source=("git+https://github.com/SHORiN-KiWATA/thunar-smart-actions.git")
sha256sums=('SKIP')

pkgver() {
    cd "$srcdir/thunar-smart-actions"
    printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

build() {
    make -C "$srcdir/thunar-smart-actions"
}

check() {
    cd "$srcdir/thunar-smart-actions"
    python -B -m unittest test_paste
}

package() {
    cd "$srcdir/thunar-smart-actions"
    make DESTDIR="$pkgdir" install
    install -Dm644 README.md "$pkgdir/usr/share/doc/thunar-smart-actions/README.md"
}
