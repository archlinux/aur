# Maintainer: Brijesh8291 <brijeshsundi@gmail.com>

# NOTE: '-bin' suffix not applied as per Arch Nonfree Applications Package
#       Guidelines (as there will never be a source release)
pkgname=rtt-rstudio
# INFO: Upstream Binary Release Date: 2026-NOV-19
pkgver=5.5.191869
pkgrel=1
# INFO: Full publisher-provided description for reference:
#   R-Studio is a powerful cost-effective undelete and data recovery software utility.
#   Empowered by the new unique data recovery technologies, it is the most comprehensive
#   data recovery solution for recovery files from FAT/exFAT, NTFS/NTFS5 (created or updated
#   by Windows 2000 - 10), ReFS, HFS/HFS+/APFS (Macintosh), Little and Big Endian variants
#   of UFS1/UFS2 (FreeBSD/OpenBSD/NetBSD/Solaris) and Ext2FS/Ext3FS/Ext4FS (Linux). It
#   functions on local disks, even if such partitions are formatted, damaged or deleted.
#   Flexible parameter settings give you absolute control over data recovery.
pkgdesc="R-Studio is a powerful cost-effective undelete and data recovery software utility (non-free)."
arch=('x86_64' 'i686')
url="https://www.r-studio.com/data_recovery_linux/"
license=('LicenseRef-custom')
depends=(
  'xdg-utils'
  'polkit'
  'hicolor-icon-theme'
  'gcc-libs'
  'glibc'
  'alsa-lib'
  'freetype2'
)
provides=('r-studio-for-linux-bin')
conflicts=('r-studio-for-linux-bin')
# proprietary prebuilt binaries: leave them untouched
options=('!strip' '!debug')
source=("${pkgname}-eula-PopupEulaDRC-R-Studio-For-Linux.html::https://www.r-studio.com/includes/eula/PopupEulaDRC.shtml?R-Studio-for-Linux"
  "${pkgname}-Free-Linux-Recovery-Manual.pdf::https://www.r-studio.com/downloads/Free_Linux_Recovery_Manual.pdf"
)
# versioned local names so an old cached rpm is never reused
source_x86_64=("RStudio5_x64-${pkgver}.rpm::https://www.r-studio.com/downloads/RStudio5_x64.rpm")
source_i686=("RStudio5_i386-${pkgver}.rpm::https://www.r-studio.com/downloads/RStudio5_i386.rpm")
# run 'updpkgsums' before building: these are still the 5.4 checksums
sha512sums=('397f89462ed0725b1992122bafc8d56e58c659b07391617c42869559dde9958a911ccaa7de2b6ab715d5a12c3d2a1eccca4812fc6eb6ebfd3521cc89e99d93ce'
            '1980141a1a3a90a57469dc9f1bda5d4d6e494e6d71bece0b8a99e96363a4b848a19e1bc6f59fd012792477bae7807201d6ea2e6ca2a62c518c87cb2d1d047b33')
sha512sums_x86_64=('ba24ee9454976f1ad98e878a7ecd73d75d25584a9721097803946f542a62d5d887d7ca2f1ba0aa52cf2bc3c00d363d8d740c8f091b6a5725a512a7080421c369')
sha512sums_i686=('dccde247e179de2d5bdbb65b305464593b2d690692fcb9adaa00c65243189b64065920481ac6addd86139d962e0072268b7ccfd58bee903ed6655eae3cd9b8ad')

prepare(){
  cd "${srcdir}"

  # remove menu file (irrelevant to Arch Linux and friends)
  rm -rf "${srcdir}/usr/share"

  # remove error reporter (nobody likes a snitch; also - this is not a supported distribution)
  rm -f "${srcdir}/usr/local/R-Studio/bin/ErrorReport"

  # move publisher-provided XDG desktop file to root of source directory
  mv "${srcdir}/usr/local/R-Studio/share/${pkgname}.desktop" "${srcdir}/${pkgname}.desktop"

  # move file containing PolicyKit action definitions to root of source directory
  mv "${srcdir}/usr/local/R-Studio/share/com.r-tt.pkexec.rstudio.policy" "${srcdir}/com.r-tt.pkexec.rstudio.policy"
}

package() {
  cd "${srcdir}"

  # copy prepared binary files to intermediate packaging directory
  cp -ar "${srcdir}/usr" "${pkgdir}"

  # avoid clashing with /usr/bin/rstudio from the RStudio IDE packages
  mv "${pkgdir}/usr/bin/rstudio" "${pkgdir}/usr/bin/rtt-rstudio"

  # install publisher-provided XDG desktop file
  install -D -m644 "${srcdir}/${pkgname}.desktop" "${pkgdir}/usr/share/applications/${pkgname}.desktop"

  # install PolicyKit action definitions
  install -D -m644 "${srcdir}/com.r-tt.pkexec.rstudio.policy" "${pkgdir}/usr/share/polkit-1/actions/com.r-tt.pkexec.rstudio.policy"

  # install copies of icons for XDG utilities in standard location
  for i in 16 24 32 48 64 256; do
    install -D -m644 "${pkgdir}/usr/local/R-Studio/share/logo_${i}.png" "${pkgdir}/usr/share/icons/hicolor/${i}x${i}/apps/${pkgname}.png"
  done

  # install end-user license agreement
  install -D -m644 "${srcdir}/${pkgname}-eula-PopupEulaDRC-R-Studio-For-Linux.html" "${pkgdir}/usr/share/licenses/${pkgname}/${pkgname}-eula-PopupEulaDRC-R-Studio-For-Linux.html"

  # install usage / recovery manual
  install -D -m644 "${srcdir}/${pkgname}-Free-Linux-Recovery-Manual.pdf" "${pkgdir}/usr/share/doc/${pkgname}/${pkgname}-Free-Linux-Recovery-Manual.pdf"
}
