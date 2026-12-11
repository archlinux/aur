# SPDX-License-Identifier: 0BSD

pkgname=orbiter-audio
pkgver=2.0.0
pkgrel=1
pkgdesc='Handpan, gong, and bowl instrument and effect plugins (CLAP and VST3)'
arch=('x86_64')
url='https://orbiter.audio/'
license=('LicenseRef-proprietary')
depends=('glibc' 'libgcc' 'libx11' 'libxcb')
makedepends=('binutils' 'libarchive')
options=('!strip')
source_x86_64=("orbiter-audio_${pkgver}_amd64.deb::https://downloads.orbiter.audio/latest/linux")
noextract=("orbiter-audio_${pkgver}_amd64.deb")
sha256sums_x86_64=('aa3a275a37a1996e14486bd24c46434ecb11991e797a2675a4a8c8ef93d35fd2')

package() {
  ar p "${srcdir}/orbiter-audio_${pkgver}_amd64.deb" data.tar.zst | bsdtar --no-same-owner -xf - -C "${pkgdir}"
}
