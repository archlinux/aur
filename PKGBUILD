# Maintainer: Fabio 'Lolix' Loli <fabio.loli@disroot.org> -> https://github.com/FabioLolix
# Contributor: HurricanePootis <hurricanepootis@protonmail.com>
# Contributor: graysky <graysky AT archlinux DOT us>
# Contributor: jiribb <jiribb@gmail.com>
# Contributor: David Spicer <azleifel at googlemail dot com>
# Contributor: Andrew Brouwers
# Contributor: ponsfoot <cabezon dot hashimoto at gmail dot com>
# Contributor: Stefan Husmann <stefan-husmann@t-online.de>

pkgbase=handbrake-full
pkgname=(handbrake-full handbrake-full-cli)
pkgver=1.12.0
pkgrel=1
pkgdesc="Multithreaded video transcoder. Enabled: x265, nvenc, nvdec, fdk-aac, qsv, vce, numa, hardened, libdovi"
arch=(x86_64)
url="https://handbrake.fr/"
license=(LicenseRef-Unredistributable)
source=("git+https://github.com/HandBrake/HandBrake.git#tag=${pkgver}")
_commondeps=(
    bzip2
    glibc
    jansson
    lame
    libass
    libdrm
    libgcc
    libjpeg-turbo
    libstdc++
    libtheora
    libva
    libvorbis
    libvpx
    numactl
    opus
    speex
    x264 libx264.so
    xz
    zlib
    )
_guideps=(
    gdk-pixbuf2
    glib2
    gst-plugins-base
    gtk4
    hicolor-icon-theme
    #libgudev
    libxml2
    pango
    )
makedepends=(
    cargo-c
    clang
    cmake
    git
    intltool
    llvm
    meson
    nasm
    python
    wget
    "${_commondeps[@]}"
    "${_guideps[@]}"
    )
optdepends=(
    'amf-amdgpu-pro: for enabling AMD AMF' # Still true?
    'cuda: for Nvidia users, enable Nvidia nvdec'
    'intel-media-sdk: for enabling Intel QSV'
    'nvidia-utils: for Nvidia users, enable Nvidia nvenc'
    )
sha256sums=('063d2e9e2805618046fee410070f98b023e5f0c47002535c15a11e5f3fd98bef')
options=(!lto)

build() {
  # warning when build with -D_FORTIFY_SOURCE=3 (Arch Linux default)
  export CFLAGS="${CFLAGS/D_FORTIFY_SOURCE=3/D_FORTIFY_SOURCE=2}"
  export CXXFLAGS="${CXXFLAGS/D_FORTIFY_SOURCE=3/D_FORTIFY_SOURCE=2}"

  cd "HandBrake"

  ./configure \
    --prefix=/usr \
    --harden \
    --enable-x265 \
    --enable-numa \
    --enable-libdovi \
    --enable-nvenc \
    --enable-nvdec \
    --enable-qsv \
    --enable-vaapi \
    --enable-amfdec \
    --enable-vce

  make -C build
}

package_handbrake-full() {
  pkgdesc="Multithreaded video transcoder"
  depends=("${_commondeps[@]}" "${_guideps[@]}" "${_implicitdeps[@]}")
  optdepends+=('gst-plugins-good: for video previews'
               'gst-libav: for video previews')
  provides=(handbrake)
  conflicts=(handbrake)

  cd "HandBrake"
  make DESTDIR="${pkgdir}" -C build install
  install -D LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
  rm "${pkgdir}/usr/bin/HandBrakeCLI"
}

package_handbrake-full-cli() {
  pkgdesc="Multithreaded video transcoder (CLI)"
  depends=("${_commondeps[@]}" "${_implicitdeps[@]}")
  provides=(handbrake-cli)
  conflicts=(handbrake-cli)

  cd "HandBrake"
  install -D build/HandBrakeCLI "${pkgdir}/usr/bin/HandBrakeCLI"
  install -D LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
