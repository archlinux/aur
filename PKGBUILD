# Maintainer: sun2nic
# Based on the wine-staging package from the Arch Linux extra repository:
# Contributor: Felix Yan <felixonmars@archlinux.org>
# Contributor: Peter Jung <ptr1337@archlinux.org>
# Contributor: Sven-Hendrik Haase <svenstaro@archlinux.org>
# Contributor: Jan "heftig" Steffens <jan.steffens@gmail.com>
# Contributor: Eduardo Romero <eduardo@archlinux.org>
# Contributor: Giovanni Scafora <giovanni@archlinux.org>

pkgname=wine-staging-mr10060
pkgver=11.23
pkgrel=1

_pkgbasever=${pkgver/rc/-rc}
_winever=$_pkgbasever
#_winever=${_pkgbasever%.*}

source=("git+https://gitlab.winehq.org/wine/wine.git?signed#tag=wine-$_pkgbasever"
        "git+https://gitlab.winehq.org/wine/wine-staging.git#tag=v$_pkgbasever"
        0001-comdlg32-xdg-desktop-portal-mr10060.patch
        0002-comdlg32-portal-wow64-table.patch
        0003-comdlg32-portal-responsive-and-listeners.patch
        0004-comdlg32-portal-chosen-file-type.patch
        0005-comdlg32-portal-parent-window.patch
        30-win32-aliases.conf
        wine-binfmt.conf)
sha512sums=('063952af1509fba9ef61a3727fd65d216485633b1902cc676798d8c58fdd1b63f4666f852d670712b2be89a2578aa9b0668d0818d48dc6dcbb85aa6be8a43f53'
            '72a751f6b432fcbc7db85ae945f6a3f2c7015ce85a7c84a0c869c61a348ca36bf461925eabfc111e38d49b4608bfdfda27605c47f4bd3d2415b055296fb8f4b0'
            'cbc15e965bed5f36debdf937bbc392563cdf56def461155d02b8f08093014c399eb0df10bd2f164303acb9708c2b32756b3422aec01ec4cc6bfa7fdcd72c1bd1'
            'bdda8fb737e9fefd66c65f63bd48250eb244b6001fa16d60e607b846d71e7aed3af22200b939d499cf2d0f246aa2c20a2519b82eeb5553e58870759b551fe4b2'
            '2f7d2d38663a200077a35e92472c874d90fea7aef6db27803eccf00011faf38607b4525c0af06f37f21ae51523ddff5cd55cd9ffab4377103f1b02900ecc1ef5'
            '62bfaa85ad632270e6aadbb4beaa4fcba04f94bebac9039f11f98aa24e924ed592f6fa093708a5dc183537bba0dfc7302a00bc97bd0090f63e66160e4d898709'
            '8415f06d21e44a305ffc3ac3c1d62a9698ed96ff634b7850117fc0c89d6dad91ad42ffde0705820fb364cc7f34a7be781b9d1eca4ec6e2402f82fa68c811f0d9'
            '6e54ece7ec7022b3c9d94ad64bdf1017338da16c618966e8baf398e6f18f80f7b0576edf1d1da47ed77b96d577e4cbb2bb0156b0b11c183a0accf22654b0a2bb'
            'bdde7ae015d8a98ba55e84b86dc05aca1d4f8de85be7e4bd6187054bfe4ac83b5a20538945b63fb073caab78022141e9545685e4e3698c97ff173cf30859e285')
validpgpkeys=(5AC1A08B03BD7A313E0A955AF5E6E9EEB9461DD7
              DA23579A74D4AD9AF9D3F945CEFAC8EAAF17519D)

pkgdesc="Wine Staging with XDG Desktop Portal file dialogs (Wine MR !10060)"
url="https://www.wine-staging.com"
arch=(x86_64)
options=(!lto pestrip)
license=(LGPL-2.1-or-later)
depends=(
  attr
  dbus
  desktop-file-utils
  fontconfig
  freetype2
  glibc
  libgcc
  gettext
  libpcap
  libunwind
  libxcursor
  libxkbcommon
  libxi
  libxrandr
  wayland
  ntsync-autoload
)
makedepends=(
  alsa-lib
  ffmpeg
  git
  gnutls
  gst-plugins-base-libs
  gtk3
  libcups
  libgphoto2
  libpulse
  libva
  libxcomposite
  libxinerama
  libxxf86vm
  mesa
  mingw-w64-gcc
  opencl-headers
  opencl-icd-loader
  pcsclite
  perl
  samba
  sane
  sdl2
  unixodbc
  v4l-utils
  vulkan-headers
  vulkan-icd-loader
)
optdepends=(
  alsa-lib
  alsa-plugins
  cups
  dosbox
  ffmpeg
  gnutls
  gst-plugins-bad
  gst-plugins-base
  gst-plugins-base-libs
  gst-plugins-good
  gst-plugins-ugly
  gtk3
  libgphoto2
  libpulse
  libva
  libxcomposite
  libxinerama
  opencl-icd-loader
  pcsclite
  samba
  sane
  sdl2
  unixodbc
  v4l-utils
  vulkan-icd-loader
  wine-gecko
  wine-mono
  "xdg-desktop-portal: native file dialogs"
)
provides=("wine=$pkgver" "wine-staging=$pkgver")
conflicts=('wine')
install=wine.install

prepare() {
  # Get rid of old build dirs
  rm -rf $pkgname-64-build
  mkdir $pkgname-64-build

  cd wine
  # apply wine-staging patchset
  ../wine-staging/staging/patchinstall.py --backend=git-apply --all

  # Apply the portal patches after Staging, because both change winecfg.
  # --index tracks the new files, so makepkg can reset the tree on a rebuild.
  git apply --index "$srcdir"/000[1-5]-comdlg32-*.patch
}

build() {
  # Apply flags for cross-compilation
  export CROSSCFLAGS="-O2 -pipe -g"
  export CROSSCXXFLAGS="-O2 -pipe -g"
  export CROSSLDFLAGS="-Wl,-O1"

  # Make sure correct source file paths are recorded in debug information,
  # so that wine crash reports can have correct paths
  if [[ $CFLAGS =~ (-ffile-prefix-map=[^[:space:]]+) ]]; then
    CROSSCFLAGS="$CROSSCFLAGS ${BASH_REMATCH[1]}"
    CROSSCXXFLAGS="$CROSSCXXFLAGS ${BASH_REMATCH[1]}"
  fi

  cd "$srcdir/$pkgname-64-build"
  ../wine/configure \
    --prefix=/usr \
    --libdir=/usr/lib \
    --with-dbus \
    --disable-tests \
    --enable-archs=x86_64,i386 \
    --enable-build-id

  make
}

package() {
  cd "$srcdir/$pkgname-64-build"
  make prefix="$pkgdir/usr" \
    libdir="$pkgdir/usr/lib" \
    dlldir="$pkgdir/usr/lib/wine" install

  # Font aliasing settings for Win32 applications
  install -d "$pkgdir"/usr/share/fontconfig/conf.{avail,default}
  install -m644 "$srcdir/30-win32-aliases.conf" "$pkgdir/usr/share/fontconfig/conf.avail"
  ln -s ../conf.avail/30-win32-aliases.conf "$pkgdir/usr/share/fontconfig/conf.default/30-win32-aliases.conf"
  install -Dm 644 "$srcdir/wine-binfmt.conf" "$pkgdir/usr/lib/binfmt.d/wine.conf"
}

# vim:set ts=8 sts=2 sw=2 et:
