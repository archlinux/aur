# Maintainer: nardholio <nardholio at gmail dot com>
# Contributor: Cynthetika <opensource AT cynthetika DOT com>

pkgname=android-image-kitchen
pkgver=3.8.r20251017
pkgrel=1
pkgdesc="Automated scripts to inspect and rebuild Android boot images, built from source, using host binaries to the max extent possible."
## for further details and discussion, see also:
## https://forum.xda-developers.com/t/tool-android-image-kitchen-unpack-repack-kernel-ramdisk-win-android-linux-mac.2073775/
url="https://github.com/osm0sis/Android-Image-Kitchen/tree/AIK-Linux"
arch=('x86_64' 'aarch64')
license=('LicenseRef-unknown')
depends=('cpio' 'lz4' 'lzop' 'openssl' 'uboot-tools' 'zlib')
makedepends=('git' 'pkgconf')
optdepends=('java-runtime: AVBv1 signing via boot_signer.jar')
provides=('android-image-kitchen-bin')
conflicts=('android-image-kitchen-bin')
options=('!lto')

# recipe stolen fron Nix.
_aik=1c1411bd685bbc5fb4112484af2ad07cb6807f30          # 2025-10-17
_mkbootimg=17cea80bd5af64e45cdf9e263cad7555030e0e86    # osm0sis mkbootimg
_pxa=883a33e592bc170f9da27e990d5706fbc63af052           # tag 2022.11.09
_elftool=363653ee89d7b4e1cd5e1f2c878d71acd75fc072
_unpackelf=268ba8b0ae82cba4594bb3a8ade1b7d289c0c5d6    # tag 2022.11.09
_mboot=39f59a4f1b6a754c8953172fb80cb2ea1221ed20
_mkmtkhdr=be292c5295feb8158603c8575850208ea6218a78
_dhtbsign=2b2711dff153485c549240423d9c908a2912f4b2
_loki=784e86f981b7b1c30bd0d6b401f071e47e738eb8          # djrbliss/loki
_blob=6186e33baa10ce6f1c738d7b91eb5153743105af          # AndroidRoot/BlobTools
_rk=fc2181c577ef3fb1e821818dfd07e0dac0575b74            # rkcrc only
_sony=2171258c9df50aba139b4bd1aa93295cd14d2262          # munjeni/anyxperia_dumper
_vboot=0ee734db27fe06a92b92e0bdc58c8b7f35dfaf16         # release-R145-16552.B

source=(
  "AIK-Linux-${_aik}.tar.gz::https://github.com/SebaUbuntu/AIK-Linux-mirror/archive/${_aik}.tar.gz"
  "mkbootimg-${_mkbootimg}.tar.gz::https://github.com/osm0sis/mkbootimg/archive/${_mkbootimg}.tar.gz"
  "pxa-mkbootimg-${_pxa}.tar.gz::https://github.com/osm0sis/pxa-mkbootimg/archive/${_pxa}.tar.gz"
  "elftool-${_elftool}.tar.gz::https://github.com/osm0sis/elftool/archive/${_elftool}.tar.gz"
  "unpackelf-${_unpackelf}.tar.gz::https://github.com/osm0sis/unpackelf/archive/${_unpackelf}.tar.gz"
  "mboot-${_mboot}.tar.gz::https://github.com/osm0sis/mboot/archive/${_mboot}.tar.gz"
  "mkmtkhdr-${_mkmtkhdr}.tar.gz::https://github.com/osm0sis/mkmtkhdr/archive/${_mkmtkhdr}.tar.gz"
  "dhtbsign-${_dhtbsign}.tar.gz::https://github.com/osm0sis/dhtbsign/archive/${_dhtbsign}.tar.gz"
  "loki-${_loki}.tar.gz::https://github.com/djrbliss/loki/archive/${_loki}.tar.gz"
  "BlobTools-${_blob}.tar.gz::https://github.com/AndroidRoot/BlobTools/archive/${_blob}.tar.gz"
  "rkflashtool-${_rk}.tar.gz::https://github.com/linux-rockchip/rkflashtool/archive/${_rk}.tar.gz"
  "anyxperia_dumper-${_sony}.tar.gz::https://github.com/munjeni/anyxperia_dumper/archive/${_sony}.tar.gz"
  "git+https://chromium.googlesource.com/chromiumos/platform/vboot_reference.git#commit=${_vboot}"
  "work-in-present-working-directory-only.patch"
)
sha256sums=('aef0cfb105c2de847e016397f801cd53f4f2febd5a209eb29ad669dbec289c6c'
            '807813ce7f7a4619ff5d6f3c9e0dae88565e377469a2f0e8e2fc521fe481f472'
            'd3c3db6d62fbe23b1912fed157cb302e1f4bc31df1c135f85564f1845fd900a8'
            'd1eef511a6baaed88443c49f3170b95e3762500b760abfe07411037833e160ce'
            '0c8a2cf8f032dbc367b5586d2667e471b6f0dbd251187f9eeea0e2ec0b52cce9'
            '70e0b5a289b4a237db36ab74102828167c9358575bc9bdd4bace1b395674572e'
            'b09f0afb6dc4c134a961cf0b39870c7bd9268a109f237abe05c45d0ace04d3cc'
            'd376c6d9d479464d5d02b7009b984a874c1d070ea9a22fa08bf2eb21117f6a42'
            'f125d925f3db3857f718e607e0ce120f0bf86a537eca2694509aee1116b3c641'
            'f32ddfa7bbd817e3f8cd623f5ef358b0fae4f7eb1579c9cc91e938ac71744bcf'
            'be7a6074fe0534bd8124cc6e23d390f04f72185d1d5b6e3c1a435259deeba61d'
            '19a9eeefa62a9c78c8788eec39f7b62b4bc9101505f3a00618293c35fa24b02b'
            '1531feb269719d9526c8c3a17d7e70edff9ce9bed0085f230a87ad8bf0e74e00'
            '25789c601368557523927ecfcd8966d0476e9fb066e8646fb88858f960552daf')

_relax_werror() {
  find "$1" -name Makefile -exec sed -i 's/ -Werror//' {} +
}

prepare() {
  # Extract version from source
  sed -i 's/ver="unknown"/ver="0ee734db27fe"/' "${srcdir}/vboot_reference/scripts/getversion.sh"

  local aik="${srcdir}/AIK-Linux-mirror-${_aik}"
  # Remove pre-built binaries
  rm -rf "${aik}/bin/linux" "${aik}/bin/macos" "${aik}/authors.txt"

  # apply patch to only operate on files within present working directory
  patch -p1 -d "${aik}" < "${srcdir}/work-in-present-working-directory-only.patch"

  _relax_werror "${srcdir}/mkbootimg-${_mkbootimg}"
  _relax_werror "${srcdir}/pxa-mkbootimg-${_pxa}"
  _relax_werror "${srcdir}/elftool-${_elftool}"
  _relax_werror "${srcdir}/unpackelf-${_unpackelf}"
  _relax_werror "${srcdir}/mboot-${_mboot}"
  _relax_werror "${srcdir}/mkmtkhdr-${_mkmtkhdr}"
  _relax_werror "${srcdir}/dhtbsign-${_dhtbsign}"
  # -static breaks on Arch (no glibc.a by default) and is not wanted here.
  sed -i 's/ -static//' "${srcdir}/loki-${_loki}/Makefile"
}

build() {
  local j=( -j"$(nproc)" )

  make "${j[@]}" -C "${srcdir}/mkbootimg-${_mkbootimg}" CC=gcc
  make "${j[@]}" -C "${srcdir}/pxa-mkbootimg-${_pxa}" CC=gcc
  make "${j[@]}" -C "${srcdir}/elftool-${_elftool}" CC=g++
  make "${j[@]}" -C "${srcdir}/unpackelf-${_unpackelf}" CC=gcc
  make "${j[@]}" -C "${srcdir}/mboot-${_mboot}" CC=gcc
  make "${j[@]}" -C "${srcdir}/mkmtkhdr-${_mkmtkhdr}" CC=gcc
  make "${j[@]}" -C "${srcdir}/dhtbsign-${_dhtbsign}" CC=gcc
  make -C "${srcdir}/loki-${_loki}" CC=gcc loki_tool
  make -C "${srcdir}/BlobTools-${_blob}" CC=g++ LDFLAGS="${LDFLAGS}"

  # rkcrc is a single file and does not need libusb (unlike the rest of rkflashtool).
  gcc ${CFLAGS} -O2 -o "${srcdir}/rkflashtool-${_rk}/rkcrc" \
    "${srcdir}/rkflashtool-${_rk}/rkcrc.c" ${LDFLAGS}

  # Remove vendored lz4 and use host
  local sony="${srcdir}/anyxperia_dumper-${_sony}"
  rm -f "${sony}/include/lz4.h"
  gcc ${CFLAGS} -O2 -Wall \
    -I"${sony}/include" \
    -D_FILE_OFFSET_BITS=64 -D_LARGEFILE64_SOURCE=1 \
    "${sony}/unpackbootimg.c" "${sony}/untar.c" "${sony}/sony_dump.c" \
    -o "${sony}/sony_dump" ${LDFLAGS} -lz -llz4

  # Build futility
  make "${j[@]}" -C "${srcdir}/vboot_reference" futil USE_FLASHROM=0 \
    WERROR="-Werror -Wno-error=discarded-qualifiers -Wno-error=unused-result \
    -Wno-error=stringop-overflow -Wno-error=stringop-truncation -Wno-error=deprecated-declarations"
}

package() {
  local dest="${pkgdir}/opt/${pkgname}"
  local aik="${srcdir}/AIK-Linux-mirror-${_aik}"
  # uname -m matches CARCH for the arches this package builds.
  local tools="${dest}/bin/linux/${CARCH}"

  install -d "${dest}" "${tools}" "${pkgdir}/usr/bin"
  install -m755 "${aik}/cleanup.sh" "${aik}/repackimg.sh" "${aik}/unpackimg.sh" "${dest}/"
  cp -a "${aik}/bin/." "${dest}/bin/"

  install -m755 "${srcdir}/mkbootimg-${_mkbootimg}/mkbootimg" "${tools}/mkbootimg"
  install -m755 "${srcdir}/mkbootimg-${_mkbootimg}/unpackbootimg" "${tools}/unpackbootimg"
  install -m755 "${srcdir}/pxa-mkbootimg-${_pxa}/pxa-mkbootimg" "${tools}/pxa-mkbootimg"
  install -m755 "${srcdir}/pxa-mkbootimg-${_pxa}/pxa-unpackbootimg" "${tools}/pxa-unpackbootimg"
  install -m755 "${srcdir}/elftool-${_elftool}/elftool" "${tools}/elftool"
  install -m755 "${srcdir}/unpackelf-${_unpackelf}/unpackelf" "${tools}/unpackelf"
  install -m755 "${srcdir}/mboot-${_mboot}/mboot" "${tools}/mboot"
  install -m755 "${srcdir}/mkmtkhdr-${_mkmtkhdr}/mkmtkhdr" "${tools}/mkmtkhdr"
  install -m755 "${srcdir}/dhtbsign-${_dhtbsign}/dhtbsign" "${tools}/dhtbsign"
  install -m755 "${srcdir}/loki-${_loki}/loki_tool" "${tools}/loki_tool"
  install -m755 "${srcdir}/BlobTools-${_blob}/blobpack" "${tools}/blobpack"
  install -m755 "${srcdir}/BlobTools-${_blob}/blobunpack" "${tools}/blobunpack"
  install -m755 "${srcdir}/rkflashtool-${_rk}/rkcrc" "${tools}/rkcrc"
  install -m755 "${srcdir}/anyxperia_dumper-${_sony}/sony_dump" "${tools}/sony_dump"
  install -m755 "${srcdir}/vboot_reference/build/futility/futility" "${tools}/futility"

  ln -s /usr/bin/lz4 "${tools}/lz4"
  ln -s /usr/bin/mkimage "${tools}/mkimage"
  ln -s /usr/bin/dumpimage "${tools}/dumpimage"

  ln -s "/opt/${pkgname}/cleanup.sh" "${pkgdir}/usr/bin/aik-cleanup"
  ln -s "/opt/${pkgname}/repackimg.sh" "${pkgdir}/usr/bin/aik-repack"
  ln -s "/opt/${pkgname}/unpackimg.sh" "${pkgdir}/usr/bin/aik-unpack"

  install -Dm644 "${srcdir}/mkbootimg-${_mkbootimg}/NOTICE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/NOTICE-mkbootimg"
  install -Dm644 "${srcdir}/vboot_reference/LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-vboot"
}

