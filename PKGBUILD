# Maintainer: Lone_Wolf <Lone_Wolf@klaas-de-kat.nl>
# Contributor: Evert Vorster <superchief@evertvorster.com>

# this package uses typtst and a (MIT licensed) binary plugin to create pdf documentation.
# the plugin files are located in "$srcdir"/$pkgname/src/oolite-git/Documentation/docs/typst/vendor/cmarker folder

pkgname=oolite-git
pkgver=1.93.1.r8029.1e024c95
pkgrel=1
epoch=1
pkgdesc="Open Source remake of Elite with many, many enhancements, git version"
arch=('x86_64')
url="https://oolite.space/"
license=('GPL-2.0-or-later')
groups=('game')
depends=(bash libglvnd glibc zlib gnustep-base hicolor-icon-theme libobjc libgcc 
          espeak-ng glu openal sdl3 libvorbis libpng nspr)
makedepends=(gcc-objc git meson ninja gnustep-make procps-ng gitversion typst)
source=(oolite-git::git+https://github.com/OoliteProject/oolite
        oolite-git.sh
        "quickjs-ng-0.18.0::git+https://github.com/quickjs-ng/quickjs.git#tag=v0.18.0"
)
provides=(oolite)
conflicts=(oolite)
sha512sums=('SKIP'
            '350d9f4e95b1f74385bce62729a197d5ce2b565783cebf187e4b0cc75d8bf0f89996e824a85df15c1609983136919e21dca05bad05a809b5cfc95fee509fab08'
            'f64f4c5e53190517feb17aec32a0740e0f7c6dd47f172e1232c235b73831853336ba491286659d79f1c9c9b52f616dfefd2a2476422305758d2ec735044e1cf2'
)
options=(!strip !debug)


pkgver() {
  local _ver _count _hash
  cd $pkgname
  _ver=$(git describe --tags | cut -d'-' -f1)
  _count=$(git rev-list --count HEAD)
  _hash=$(git rev-parse --short=8 HEAD)
  printf "%s.r%s.%s" $_ver $_count $_hash
}

build() {
  local meson_options=(
    --backend=ninja
    --wrap-mode=nofallback
    --force-fallback-for=quickjs-ng
    -D buildtype=plain
    -D debug=false
    -D strip_bin=true
    -D b_lto=true
    -D prefix=/usr
    -D bindir=bin
    -D datadir=share
    -D js_engine=quickjs
  )

  # symlink quickjs-ng-0.18.0 to quickjs-ng & Inject the subproject code so meson will find it
  ln -s quickjs-ng-0.18.0 quickjs-ng 
  export MESON_PACKAGE_CACHE_DIR="$srcdir"

  meson setup $pkgname _build "${meson_options[@]}"
  meson configure --no-pager _build
  meson compile -C _build
}

package() {
  meson install -C _build --destdir "$pkgdir"
  
  # Manually create needed folders
  mkdir -p "$pkgdir"/usr/share/{$pkgname,applications,icons/hicolor/256x256/apps,doc/$pkgname}

  #folders are created under /usr/share/oolite and some of the sourcecode (OBJ-C) will break if another path is used 
  # move it to stay closer to archlinux package guidelines and create symlink to prevent breakage
  pushd "$pkgdir"/usr/share
  mv oolite/* oolite-git/
  rmdir oolite
  ln -s /usr/share/$pkgname oolite
  popd
  
  # custom launcher & .desktop related
  install -m755 "$srcdir"/oolite-git.sh "$pkgdir"/usr/bin/oolite-git.sh
  install -m644 $pkgname/Resources/Textures/oolite-logo1.png "$pkgdir"/usr/share/icons/hicolor/256x256/apps/space.oolite.Oolite-git.png
  sed -e 's:Name=oolite:Name=oolite-git:' \
    -e 's:Exec=run_oolite.sh:Exec=/usr/bin/oolite-git.sh:' \
    -e 's:Icon=space.oolite.Oolite:Icon=space.oolite.Oolite-git:' \
    -e 's:StartupWMClass=oolite:StartupWMClass=oolite-git:' \
    <$pkgname/installers/FreeDesktop/space.oolite.Oolite.desktop \
    >"$pkgdir"/usr/share/applications/space.oolite.Oolite-git.desktop
  chmod 644 "$pkgdir"/usr/share/applications/space.oolite.Oolite-git.desktop
  
  # move documentation pdfs
  mv "$pkgdir"/usr/share/$pkgname/*.pdf "$pkgdir"/usr/share/doc/$pkgname/
  
}
