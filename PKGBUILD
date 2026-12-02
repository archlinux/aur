_gitname="haikei"
pkgname="${_gitname}-git"
pkgver="7e80e9b1"
pkgrel="1"
pkgdesc="Ultra-lightweight X11 animated wallpaper engine written in C (fork of xwinwrap)"
arch=("x86_64")
url="https://github.com/Konqi0139/haikei"
makedepends=("libx11" "libxext" "libxrender" "libxrandr")
provides=("xwinwrap")
conflicts=("xwinwrap")
license=(MIT)
url="https://github.com/Konqi0139/haikei.git"
source=("${pkgname}::git+${url}#commit=7e80e9b113e3caee388d3ce9870569f165a0cf44")
sha256sums=("SKIP")

package() {
  cd "${srcdir}/${pkgname}" || return 1
  make
  make install prefix="${pkgdir}/usr"
}
