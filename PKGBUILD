# Maintainer: Milk Brewster <milk on freenode>
_pkgname=anja
pkgname=${_pkgname}-git
pkgver=2.1.8.r0.467c88f
pkgrel=1
pkgdesc="A sample player/recorder for Jack"
arch=(x86_64)
url="https://github.com/milasudril/anja"
license=('GPL-3.0-only')
depends=('gtk3' 'gtksourceview3' 'jack' 'jemalloc' 'libsamplerate' 'libsndfile' 'ttf-linux-libertine')
makedepends=('xorg-server-xvfb' 'blender' 'graphviz' 'gcc' 'imagemagick' 'inkscape' 'discount' 'ruby-ronn' 'octave' 'pkgconf' 'python3' 'xdotool' 'xorg-xdpyinfo' 'libxslt' 'texlive-core' 'texlive-bin' 'texlive-latexextra' 'texlive-science' 'texlive-xetex' 'otf-latin-modern' 'otf-latinmodern-math' 'ttf-dejavu' 'git' 'jack-example-tools' 'jq' 'jansson' 'wget')
provides=()
conflicts=()
source=('git+https://github.com/milasudril/anja')
noextract=()
md5sums=('SKIP')

pkgver() {
	cd "$srcdir/${_pkgname%-git}"

# Git, tags available
	printf "%s" "$(git describe --long | sed 's/\([^-]*-\)g/r\1/;s/-/./g')"
}

prepare() {
	cd "$srcdir/${_pkgname%-git}"
  # https://wiki.archlinux.org/index.php/TeX_Live#Fonts ??
  sed -i \
    -e 's/{Latin Modern Roman}/{LMRoman10}/' \
    -e 's/{Latin Modern Sans}/{LMSans10}/' \
    doc/xetex.xsl
  sed -i 's/tar -xf /tar --no-same-owner --no-same-permissions -xf /' install
  git submodule init && git submodule update
}


build() {
	cd "$srcdir/${_pkgname%-git}"
	make
}

package() {
	cd "$srcdir/${_pkgname%-git}"
  #  make DESTDIR="$pkgdir/" install
  install -dm755 "$pkgdir/usr"
  ./install "$pkgdir/usr"
  chmod -R a+rX "$pkgdir/usr/share/help"
}
