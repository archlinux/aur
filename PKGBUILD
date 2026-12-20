# Maintainer: Fabio 'Lolix' Loli <fabio.loli@disroot.org> -> https://github.com/FabioLolix
# Contributor: txtsd <aur.archlinux@ihavea.quest>
# Contributor: Marcel Korpel <marcel[dot]korpel[at]gmail>
# Contributor: Olaf Bauer <hydro@freenet.de>

pkgname=makemkv-qt6
pkgver=2.1.0
pkgrel=1
pkgdesc="DVD and Blu-ray to MKV converter"
arch=(x86_64 i686 aarch64)
url="https://www.makemkv.com"
license=('LicenseRef-GuinpinSoft-inc-EULA' LGPL-2.1-or-later)
depends=(
    expat
    ffmpeg libavcodec.so
    glibc
    hicolor-icon-theme
    libgcc
    libstdc++
    openssl
    qt6-base
    zlib
    )
optdepends=('java-runtime: bdjava https://www.makemkv.com/bdjava/')
install=makemkv.install
provides=(makemkv)
conflicts=(makemkv)
source=(
    ${url}/download/makemkv-bin-${pkgver}.tar.gz
    ${url}/download/makemkv-oss-${pkgver}.tar.gz
    ffmpeg9.patch
    makemkv.1
    makemkvcon.1
    makemkv-2.1.0-utf8-len.patch
    makemkv-qt6.patch
    )
sha256sums=('4f8b9d23bca6721193faf65be88acfa02513a7a683cb4deaf87cf17170c51b79'
            '352123e47030b2445817900f4553940935e973490831e5bae10dc724903f3161'
            'd35ae9e841ac43297e17a08d8819b339c5058bbdfc150fab508a442365756929'
            '5573b2e4bade10d8cd258a7c235eb46f66ef8c8c97e5d5eb090c38fa0f94389b'
            'f12c0facf2f0071a9f728b138986f0a4c2b4ff6ace2dfb2e96364e215e9fda6f'
            '2c1ed69fa3b845459311f2cfc1f429246c277be1447898f40093a3298e161ec3'
            'b974e3de635a2ebf8abe83d7fa926d54c223f80a9e9164d05a99b992e9795945')

# Thanks to Gentoo patches https://codeberg.org/gentoo/gentoo/src/branch/master/media-video/makemkv/files

prepare() {
  cd "makemkv-oss-${pkgver}"
  patch -Np1 < ../ffmpeg9.patch
  patch -Np1 < ../makemkv-2.1.0-utf8-len.patch
  patch -Np1 < ../makemkv-qt6.patch
}

build() {
  # https://forum.makemkv.com/forum/viewtopic.php?p=209554#p209554
  # https://github.com/flathub/com.makemkv.MakeMKV/issues/128
  #CFLAGS+=" -fno-strict-aliasing"
  #CXXFLAGS+=" -fno-strict-aliasing"
  # using makemkv-2.1.0-utf8-len.patch here instead

  cd "${srcdir}/makemkv-oss-${pkgver}"
  ./configure --prefix=/usr
  make
}

package() {
  cd "${srcdir}/makemkv-oss-${pkgver}"
  make DESTDIR="${pkgdir}" install

  cd "${srcdir}/makemkv-bin-${pkgver}"
  install -d tmp
  echo accepted > tmp/eula_accepted
  make DESTDIR="${pkgdir}" install

  install -Dm 644 src/eula_en_linux.txt "${pkgdir}/usr/share/licenses/${pkgname}/eula_en_linux.txt"

  cd "${srcdir}/"
  install -d "${pkgdir}/usr/share/man/man1/"
  install -m 644 -t "${pkgdir}/usr/share/man/man1/" makemkv.1 makemkvcon.1
}
