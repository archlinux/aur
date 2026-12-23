pkgname=mutter-lma
_pkgname=mutter
pkgver=51.2
pkgrel=3
pkgdesc="Window manager and compositor for GNOME (hides windows marked _LMA_HIDE_FROM_SCREENCAST from screencasts and screenshots)"
url="https://gitlab.gnome.org/GNOME/mutter"
arch=(x86_64)
license=(GPL-2.0-or-later)
depends=(
  at-spi2-core
  cairo
  colord
  dconf
  egl-wayland
  fontconfig
  fribidi
  gdk-pixbuf2
  glib2
  glibc
  glycin
  gnome-desktop-4
  gnome-settings-daemon
  graphene
  gsettings-desktop-schemas
  gtk4
  harfbuzz
  iio-sensor-proxy
  lcms2
  libcanberra
  libcolord
  libdisplay-info
  libdrm
  libei
  libgcc
  libgirepository
  libglvnd
  libgudev
  libinput
  libpipewire
  libsysprof-capture
  libwacom
  libx11
  libxau
  libxcb
  libxcomposite
  libxcursor
  libxdamage
  libxext
  libxfixes
  libxi
  libxinerama
  libxkbcommon
  libxrandr
  mesa
  pango
  pipewire
  pixman
  python
  python-argcomplete
  python-dbus
  python-gobject
  startup-notification
  systemd-libs
  wayland
  xorg-xwayland
)
makedepends=(
  git
  glib2-devel
  gobject-introspection
  meson
  python-docutils
  sysprof
  wayland-protocols
)
provides=("mutter=$pkgver" libmutter-51.so)
conflicts=(mutter)
optdepends=(
  'bash-completion: Bash completions for gdctl'
)
source=(
  "git+https://github.com/GNOME/mutter.git#tag=$pkgver"
  "git+https://github.com/GNOME/gvdb.git#commit=b54bc5da25127ef416858a3ad92e57159ff565b3"
  "0001-screencast-hide-windows-marked-_LMA_HIDE_FROM_SCREENCAST.patch"
  "0002-screenshot-leave-out-windows-marked-_LMA_HIDE_FROM_SCREENCAST.patch"
  "0003-screencast-hide-windows-by-app-id-marker.patch"
  "0004-input-passthrough-for-overlay-by-app-id-marker.patch"
  "0005-seat-overlay-on-primary-monitor-by-app-id-marker.patch"
  "0006-repick-pointer-focus-for-overlay-on-input-region-change.patch"
  "0007-sticky-overlay-on-all-workspaces-by-app-id-marker.patch"
  "0008-screencast-show-the-default-cursor-over-windows-hidden-from-screencast.patch"
  "0009-screencast-keep-hidden-windows-out-of-culling-and-window-clones.patch"
)
b2sums=('b5d7a1cab2f2b244dd0e5383893dfb0a86652cccf3a3ec004d36636e4bdd9251dc30606ad3cc783c0052850c0d9e7467b537e3b7464de7ebf2d11331e6fd0b53'
        'f989bc2ceb52aad3c6a23c439df3bbc672bc11d561a247d19971d30cc85ed5d42295de40f8e55b13404ed32aa44f12307c9f5b470f2e288d1c9c8329255c43bf'
        'c11a79eb3d6a2ac0f4cd1ade293360c57173ba249ed61995a85866951b332884310038092267bc64ad2ff64e17724aae8efdc4020d5343bf3721be921ea8e337'
        'c6f95a6b5bc98f43ff3c8df1ff367b8e5488b141849e7b386aec7a227d1a95d07d7576e7f2059afa00b5a05e706d2e76b6a4bb05bb461a3ec6b4cd9225094065'
        'edaf2ac559b4dfbab04b5fccd29d85503ad9e93aa2add79246986f90540d02c89206041ab3068fd5651dd2d457b519819755750384291ad9e05361ac5980f1f5'
        'bfa1936a800094c5ad0d27c4e5eecfaf92080c70cf78d5845214a2bc4afcb7cabf230b1e464d5acdad60a7a9392abf500c6aeb33335e766dd47187967ec0823c'
        '2b8ec6cf23313aaac64d43d869376ffecce56a25c931e47dc98b2d4eb445ee877886177815a309b34c56129361c6f74d0dbc86e5d5a365d2c62b8bd479eb9c6f'
        '424207eeaab29b9d70701732de48f53b2609ed26225ac8ee1465a8a3220066fcc2b0f3689cc9530f14116c68707cb473cb91cdbfd7cc84ffc9288d7c9afafa83'
        '69ca384e7d7e275c32959b4f27ac4917cc74a635c93e94072e8d3184dc462b2f91553b6e4e04f14e76d95bea342630a6fed9b4c4e29adcd0049208f9d53bc2ea'
        'bbd9cf8900b066c2dac297bfce9109bc5cc18d75f510f1d2b6e8f71676ae0c8f1e9f26fa25a661173749298339ae0da6ee53cca5c72efee21dacf9529d729ca2'
        '796031260a549587bb517c0d7fb18db9e56b0d4d1f871aa553fb4de620966fb5d01c6d83a58a16eb56337f011a4aa0ce82a670b77c79a777e94d15ea59b937fc')

prepare() {
  cd $_pkgname
  git apply -3 ../0001-screencast-hide-windows-marked-_LMA_HIDE_FROM_SCREENCAST.patch
  git apply -3 ../0002-screenshot-leave-out-windows-marked-_LMA_HIDE_FROM_SCREENCAST.patch
  git apply -3 ../0003-screencast-hide-windows-by-app-id-marker.patch
  git apply -3 ../0004-input-passthrough-for-overlay-by-app-id-marker.patch
  git apply -3 ../0005-seat-overlay-on-primary-monitor-by-app-id-marker.patch
  git apply -3 ../0006-repick-pointer-focus-for-overlay-on-input-region-change.patch
  git apply -3 ../0007-sticky-overlay-on-all-workspaces-by-app-id-marker.patch
  git apply -3 ../0008-screencast-show-the-default-cursor-over-windows-hidden-from-screencast.patch
  git apply -3 ../0009-screencast-keep-hidden-windows-out-of-culling-and-window-clones.patch
}

build() {
  local meson_options=(
    -D docs=false
    -D installed_tests=false
    -D tests=disabled
  )

  CFLAGS="${CFLAGS/-O2/-O3} -fno-semantic-interposition"
  LDFLAGS+=" -Wl,-Bsymbolic-functions"

  export MESON_PACKAGE_CACHE_DIR="$srcdir"

  arch-meson $_pkgname build "${meson_options[@]}"
  meson compile -C build
}

package() {
  meson install -C build --no-rebuild --destdir "$pkgdir"

  rm -r "$pkgdir"/usr/lib/mutter-devkit
  rm "$pkgdir"/usr/share/applications/org.gnome.Mutter.Mdk.desktop
  rm "$pkgdir"/usr/share/icons/hicolor/scalable/apps/org.gnome.Mutter.Mdk.Devel.svg
  rm "$pkgdir"/usr/share/icons/hicolor/scalable/apps/org.gnome.Mutter.Mdk.svg
  rm "$pkgdir"/usr/share/icons/hicolor/symbolic/apps/org.gnome.Mutter.Mdk-symbolic.svg
  find "$pkgdir"/usr/share -type d -empty -delete
}
