# Maintainer:  Chris Severance aur.severach aATt spamgourmet dott com

# 1 for RAID
# 0 for non RAID (smaller)
_opt_RAID=0

set -u
pkgname='seagate-seachest'
# Version is numbered according to Basics, formerly the firmware upgrader
# The package version is the second set of numbers #_#_#, not the first #.#.#.
_pkgver='26.03.1'
pkgver="${_pkgver//-/.}"
pkgrel=1
pkgdesc='Seagate SeaChest suite including Basics Configure (sctReadTimer,TLER,writecache) Erase (secure,trim) Firmware (update) Format (setSectorSize) GenericTests Info Lite PowerControl SMART Security, formerly seaflashlin'
arch=('x86_64')
url='https://www.seagate.com/support/software/seachest/'
#url='https://github.com/Seagate/ToolBin/tree/master/SeaChest'
#url='https://github.com/Seagate/openSeaChest'
license=('custom')
#depends=('gcc-libs')
#depends+=('ncurses5-compat-libs') # no longer as of version 3
#if [ "${_opt_RAID}" -ne 0 ]; then
#  makedepends=('unzip')
#fi
options=('!strip' '!debug')
source=("SeaChestUtilities_${_pkgver}.zip::https://www.seagate.com/content/dam/seagate/migrated-assets/old-support-files/seachest/SeaChestUtilities.zip") # Linux is contained within the Windows download
_srcdir='SeaChestUtilities'
md5sums=('35ff6feaa0aa4180fb51760ec976fca2')
sha256sums=('fe566b0d4791696d90210fa5f0d1dc0467e0fa05d74376e7f28e40dbf34fd8b4')

pkgver_disabled() {
  sed -E -n -e 's/^ SeaChest_Basics Version: ([^ ]+).*$/\1/p' 'SeaChest_Combo_UserGuides.txt' | sed -e 's:-:.:'
}

prepare() {
  local -
  set -u
  cd "${_srcdir}"
  grep -Fe ' Version:' 'SeaChest_Combo_UserGuides.txt'
  #grep -Fe ' Version:' 'SeaChest_Combo_UserGuides.txt' > "${startdir}/SeaChest.Version.${pkgver}.txt"
  #chmod -R 755 'Linux/Lin64'
  local _newver
  _newver="$(sed -E -n -e 's/^ SeaChest_Basics Version: ([^ ]+).*$/\1/p' 'SeaChest_Combo_UserGuides.txt' | sed -e 's:-:.:')"
  if [ "${pkgver}" != "${_newver}" ]; then
    echo "New Version ${_newver}"
    set +u
    exit 1
  fi
}

package() {
  local -
  set -u
  cd "${_srcdir}"
  install -Dpm644 'About.SeaChest.txt' -t "${pkgdir}/usr/share/licenses/${pkgname}"
  local _trim
  if [ "${_opt_RAID}" -eq 0 ]; then
    case "${CARCH}" in
    x86_64) pushd $(find 'Linux/Non-RAID' -type 'd' -name 'x86_64') > /dev/null; _trim='_linux_x86_64';;
    *arm*) pushd $(find 'Linux/Non-RAID' -type 'd' -name 'aarch64') > /dev/null; _trim='_linux_aarch64';;
    esac
    for _f in SeaChest*; do
      install -Dpm744 "${_f}" "${pkgdir}/usr/bin/${_f%%${_trim}*}"
    done
  else
    case "${CARCH}" in
    x86_64) pushd $(find 'Linux/RAID' -type 'd' -name 'storarc') > /dev/null; _trim='_linux_x86_64';;
    #*arm*) pushd $(find 'Linux/RAID' -type 'd' -name 'aarch64_RAID') > /dev/null; _trim='_linux_aarch64';;
    esac
    install -d "${pkgdir}/tmp"
    local _f _fx
    for _f in SeaChest*.zip; do
      #unzip -q -o -d "${pkgdir}/tmp" "${_f}"
      bsdtar -C "${pkgdir}/tmp" -xf "${_f}"
    done
    pushd "${pkgdir}/tmp" > /dev/null
    for _f in SeaChest*; do
      #unzip -q -P 'I-have-read-and-accept-the-Seagate-and-Broadcom-Licenses' "${_f}"
      bsdtar --passphrase 'I-have-read-and-accept-the-Seagate-and-Broadcom-Licenses' -xf "${_f}"
    done
    install -Dpm644 *.txt *.pdf -t "${pkgdir}/usr/share/licenses/${pkgname}"
    for _f in SeaChest*/SeaChest*; do
      install -Dpm744 "${_f}" "${pkgdir}/usr/bin/${_f%%${_trim}*}"
    done
    popd > /dev/null
    rm -rf "${pkgdir}/tmp"
  fi
  popd > /dev/null
  install -d "${pkgdir}/usr/share/doc"
  mv 'doc' "${pkgdir}/usr/share/doc/${pkgname}"
  mv 'SeaChest_Combo_UserGuides.txt' "${pkgdir}/usr/share/doc/${pkgname}"
  #install -d "${pkgdir}/usr/share"
  #mv 'man' "${pkgdir}/usr/share"
}
set +u
