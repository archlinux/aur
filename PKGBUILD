# Maintainer: taotieren <admin@taotieren.com>
# Contributor: edward-p <edward At edward-p Dot xyz>

pkgname=proxmark3-iceman-git
pkgver=4.23346.r1400.ged805ec
pkgrel=1
pkgdesc='RRG / Iceman repo - Proxmark3 RDV4.0 and other Proxmark3 platforms.'
arch=('x86_64')
url='https://github.com/RfidResearchGroup/proxmark3'
license=('GPL-3.0-or-later')
_pydeps=(
  cryptography
  bitarray
  bitstring
  pyaudio
  pycryptodomex
  pyscard
  pyserial
  requests
  numpy
)
depends=(
  'bash'
  'bzip2'
  'readline'
  'libatomic'
  'libgcc'
  'libstdc++'
  'lua54'
  'lz4'
  'jansson'
  'perl'
  'python'
  "${_pydeps[@]/#/python-}"
  #   'libsndfile'
  #   'bluez'
  'bluez-libs'
  'gd'
  'qt5-base'
  'openssl'
  'zlib'
)
makedepends=(
  'git'
  'arm-none-eabi-gcc'
  'arm-none-eabi-newlib'
  'qt5-tools'
  'pkgconf'
)
# checkdepends=(
#   python-pyopenssl
#   python-cryptography
#   python-pip
#   python-pipx
#   )
options=(!buildflags !strip)
provides=('proxmark3' 'proxmark3-iceman')
conflicts=('proxmark3' 'proxmark3-iceman')
replaces=($pkgname'-generic' $pkgname'-rdv4')
source=("$pkgname::git+${url}.git"
  "${pkgname}.install")
sha512sums=('SKIP'
  'dd9b4a37918fcd2a646090b1805de159ec05fec337f14aac09ff476c164551d94c16085bae19be8a1f8f3eb66c0470f98b728f3bf1b48a7ab5b94f99e753afe7')
install=${pkgname}.install

pkgver() {
  cd "${srcdir}/${pkgname}"
  (
    set -o pipefail
    git describe --long --tag --abbrev=7 2>/dev/null | sed 's/^v//g;s/\([^-]*-g\)/r\1/;s/-/./g' ||
      printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
  )
}

prepare() {
  git -C "${srcdir}/${pkgname}" clean -dfx
}

build() {
  export DESTDIR="build"
  export PREFIX="/usr"
  export UDEV_PREFIX="/usr/lib/udev/rules.d"
  export CXXFLAGS="-Wall -Wextra -fPIC"

  cd "${srcdir}/${pkgname}"

  sed -i 's|PLATFORM=PM3OTHER|PLATFORM=PM3GENERIC|g' common_arm/Makefile.hal

  mkdir "$DESTDIR"

  _jobs=${NPROC:-$(nproc)}

  STANDALONE_MODES=(
    'LF_SKELETON'
    'LF_EM4100EMUL'
    'LF_EM4100RSWB'
    'LF_EM4100RSWW'
    'LF_EM4100RWC'
    'LF_HIDBRUTE'
    'LF_MULTIHID'
    'LF_NEDAP_SIM'
    'LF_PROXBRUTE'
    'LF_PROX2BRUTE'
    'LF_SAMYRUN'
    'HF_14ASNIFF'
    'HF_14BSNIFF'
    'HF_15SIM'
    'HF_15SNIFF'
    'HF_AVEFUL'
    'HF_CRAFTBYTE'
    'HF_DOEGOX_AUTH0'
    'HF_DOEGOX_COMMIT'
    'HF_EMVPNG'
    'HF_LEGIC'
    'HF_MATTYRUN'
    'HF_MSDSAL'
    'HF_TCPRST'
    'HF_TMUDFORD'
    'HF_UNISNIFF'
    'HF_YOUNG'
    'DANKARMULTI'
  )
  RDV4_STANDALONE_MODES=(
    'LF_HIDFCBRUTE'
    'LF_ICEHID'
    'LF_NEXID'
    'LF_THAREXDE'
    'HF_14ASNIFF'
    'HF_BOG'
    'HF_CARDHOPPER'
    'HF_COLIN'
    'HF_ICECLASS'
    'HF_LEGICSIM'
    'HF_LEGIC_RDV4'
    'HF_MFCSIM'
    'HF_REBLAY'
    'HF_ST25_TEAROFF'
  )
  BT_STANDALONE_MODES=(
    'HF_CARDHOPPER'
    'HF_REBLAY'
  )
  HF_COLIN_SKIP=(
    'SKIP_LF=1'
    'SKIP_HITAG=1'
    'SKIP_EM4x50=1'
    'SKIP_EM4x70=1'
    'SKIP_ZX8211=1'
    'SKIP_ISO15693=1'
    'SKIP_LEGICRF=1'
    'SKIP_ISO14443b=1'
    'SKIP_DESFIRE_SIM=1'
    'SKIP_ICLASS=1'
    'SKIP_SEOS=1'
    'SKIP_FELICA=1'
    'SKIP_NFCBARCODE=1'
    'SKIP_HFSNIFF=1'
    'SKIP_HFPLOT=1'
  )

  # Build recovery (without PLATFORM_EXTRAS and STANDALONE)
  make -j"${_jobs}" \
    PLATFORM="PM3RDV4" STANDALONE= FWTAG="rdv4-nostandalone" recovery/install
  make -j"${_jobs}" \
    PLATFORM="PM3OTHER" STANDALONE= FWTAG="other-nostandalone" recovery/install

  # Build common standalone firmwares. BTADDON is only needed by a few modes
  # and otherwise pushes DANKARMULTI over the RDV4 osimage size limit.
  for standalone in ${STANDALONE_MODES[@]}; do

    make -j"${_jobs}" \
      PLATFORM="PM3RDV4" STANDALONE="${standalone}" \
      FWTAG="rdv4-"$(echo ${standalone} | tr '[:upper:]' '[:lower:]') armsrc/install

    make -j"${_jobs}" \
      PLATFORM="PM3OTHER" STANDALONE="${standalone}" \
      FWTAG="other-"$(echo ${standalone} | tr '[:upper:]' '[:lower:]') armsrc/install

  done

  for standalone in ${RDV4_STANDALONE_MODES[@]}; do

    platform_extras=()
    if [[ " ${BT_STANDALONE_MODES[*]} " == *" ${standalone} "* ]]; then
      platform_extras=('PLATFORM_EXTRAS=BTADDON')
    fi

    skip_args=()
    if [[ "${standalone}" == "HF_COLIN" ]]; then
      skip_args=("${HF_COLIN_SKIP[@]}")
    fi

    make -j"${_jobs}" \
      PLATFORM="PM3RDV4" "${platform_extras[@]}" "${skip_args[@]}" \
      STANDALONE="${standalone}" \
      FWTAG="rdv4-"$(echo ${standalone} | tr '[:upper:]' '[:lower:]') armsrc/install

  done

  # Build & install other targets
  #   make {client,bootrom,recovery,mfc_card_only,mfc_card_reader,mfd_aes_brute,fpga_compress,cryptorf,common}/install
  make -j"${_jobs}" install
}

# check() {
#   cd "${srcdir}/${pkgname}"
# #   pipx install sslcrypto
#   make check
# }

package() {
  export DESTDIR="build"
  cd "${srcdir}/${pkgname}"
  mv "$DESTDIR"/* "${pkgdir}/"
}
