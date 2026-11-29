# Maintainer: mickael9 <mickael9@gmail.com>
# Contributor: Danny Wood <danwood76@gmail.com>
# Contributor: Peter Ivanov <ivanovp@gmail.com>
# Contributor: joat
# Submitter: BxS <bxsbxs at gmail dot com>

pkgname=microchip-mplabx-bin
pkgver=6.35
pkgrel=2
pkgdesc="IDE for Microchip PIC and dsPIC development"
arch=(x86_64)
url='http://www.microchip.com/mplabx'
license=('LicenseRef-MPLABX')
depends=(gtk2 alsa-lib libxslt libxtst java-runtime=8 java-openjfx=8 archlinux-java-run)
makedepends=(fakechroot desktop-file-utils)
optdepends=('microchip-mplabxc8-bin: C compiler for PIC10 PIC12 PIC16 PIC18 MCUs'
            'microchip-mplabxc16-bin: C compiler for PIC24 MCUs and dsPIC DSCs'
            'microchip-mplabxc32-bin: C Compiler for PIC32 MCUs'
            'microchip-mplabc18-bin: C compiler for PIC18 MCUs'
            'microchip-mplabxc-dsc-bin: C compiler dsPIC33A DSC'
            'sdcc: C compiler for PIC16/18 MCUs'
            'jdk8-zulu-fx-bin: recommended Java 8 runtime with OpenJFX support')
provides=(mplab)
conflicts=(mplab)
options=(!strip docs libtool emptydirs !zipman)
install="${pkgname}.install"

_mplabx_installer="MPLABX-v${pkgver}-linux-installer"
_mplabx_dir="/opt/microchip/mplabx/v${pkgver}"
_mplabcomm_dir="/opt/microchip/mplabcomm"

# Override DLAGENTS as microchip doesn't allow direct download if the Referer header is not provided
DLAGENTS=('https::/usr/bin/curl -qgb "" -fLC - --retry 3 --retry-delay 3 -e "https://www.microchip.com/en-us/tools-resources/develop/mplab-x-ide" -o %o %u')

source=("https://ww1.microchip.com/downloads/aemDocuments/documents/DEV/ProductDocuments/SoftwareTools/${_mplabx_installer}.tar"
        "LICENSE"
        "find-jdk.sh"
        "find-jdk.hook")

md5sums=('681636e6fcd35db61528c6cab66fb169'
         'd5145e2ea4f33b8aa975c20575ee2127'
         '2653716b46976808104f79300e842030'
         '797fd93d9fe6636eec14a9d5234418ec')

backup=("etc/mplab_ide.conf"
        "etc/mplab_ipe.conf")

PKGEXT='.pkg.tar'

build() {
  chrootdir="${srcdir}/chroot"

  rm -rf "${chrootdir}"

  mkdir -p "${chrootdir}"/{etc,usr/{bin,lib},tmp}

  # Create a fake chroot in $chrootdir to run the installer into
  ln -s /usr/bin "${chrootdir}/"

  echo "root:x:0:0:root:/root:/bin/bash" > "${chrootdir}/etc/passwd"
  echo "root:x:0:root" > "${chrootdir}/etc/group"

  echo "Extracting installers..."
  sh ${_mplabx_installer}.sh --tar xf ./${_mplabx_installer}.run
  mv ${_mplabx_installer}.run "${chrootdir}/tmp"
  chmod 0755 "${chrootdir}/tmp/${_mplabx_installer}.run"

  # Create install script in chroot
  cat << EOF > "${chrootdir}/tmp/install.sh"
#!/bin/sh
PATH=/bin
echo Running MPLABX installer...
tmp/${_mplabx_installer}.run --mode unattended --installdir "${_mplabx_dir}"
EOF

  chmod 0755 "${chrootdir}/tmp/install.sh"

  # Run the installer in the fake chroot
  fakechroot fakeroot chroot "${chrootdir}" tmp/install.sh

  # Remove MPLABCOMM installer
  rm -f "${chrootdir}${_mplabcomm_dir}"/*/MPLABCOMM-*-installer.run

  # Remove bundled JDK
  rm -rf "${chrootdir}${_mplabx_dir}/sys/java/*/*"
}

package() {
  chrootdir="${srcdir}/chroot"
  _mplabcomm_srcdir=("${chrootdir}${_mplabcomm_dir}"/*)
  _mplabcomm_version=$(basename "${_mplabcomm_srcdir}")
  _mplabcomm_dstdir="${_mplabcomm_dir}/${_mplabcomm_version}"

  #
  # Copy phase: copy stuff from ${chrootdir} to ${pkgdir}
  #

  # Copy the main program files (excluding MPLABCOMM)
  mkdir -p "${pkgdir}${_mplabx_dir}"
  cp -R "${chrootdir}/${_mplabx_dir}"/*/ "${pkgdir}${_mplabx_dir}"

  # Install MPLABCOMM
  mkdir -p "${pkgdir}${_mplabcomm_dstdir}"
  cp -R "${_mplabcomm_srcdir}/"* "${pkgdir}${_mplabcomm_dstdir}"

  # Copy desktop files and icons
  mkdir -p "${pkgdir}/usr"
  cp -R "${chrootdir}/usr/share" "${pkgdir}/usr"

  # Copy stuff from /etc/.mplab_ide (wich also includes some binaries)
  mkdir -p "${pkgdir}/etc"
  cp -R "${chrootdir}/etc/.mplab_ide/" "${pkgdir}/etc/"

  # Install udev rules
  install -Dm 644 -t "${pkgdir}/usr/lib/udev/rules.d/" "${chrootdir}/etc/udev/rules.d"/*

  #
  # Patch phase: apply fixes inside ${pkgdir}
  #

  # Fix ugly fonts
  sed -i 's/^default_options="/default_options="-J-Dawt.useSystemAAFontSettings=on /' "${pkgdir}${_mplabx_dir}/mplab_platform/etc/"mplab_{ide,ipe}.conf

  # Rename udev rules to avoid conflict with jlink-software-and-documentation
  mv "${pkgdir}"/usr/lib/udev/rules.d/{99-jlink,98-jlink-mplabx}.rules

  # Replace the bundled Java runtime with a symlink to /opt/microchip/mplabx/java
  # which is symlinked to the real JDK by the pacman hook
  bundled_runtime_name=$(basename "${pkgdir}${_mplabx_dir}/sys/java"/*/)
  rm -rf "${pkgdir}${_mplabx_dir}/sys/java/${bundled_runtime_name}"
  ln -s /opt/microchip/mplabx/java "${pkgdir}${_mplabx_dir}/sys/java/${bundled_runtime_name}"

  # Install config file to /etc and create a symlink at their old location
  for conf in mplab_ide.conf mplab_ipe.conf; do
    install -Dm 644 -t "${pkgdir}/etc/" "${pkgdir}${_mplabx_dir}/mplab_platform/etc/${conf}"
    ln -sf "/etc/${conf}" "${pkgdir}${_mplabx_dir}/mplab_platform/etc/${conf}"
  done

  # Create executable symlinks
  mkdir -p "${pkgdir}/usr/bin/"
  ln -sf "${_mplabx_dir}/mplab_platform/bin/mplab_ide" "${pkgdir}/usr/bin/"
  ln -sf "${_mplabx_dir}/mplab_platform/bin/mdb.sh" "${pkgdir}/usr/bin/mplab_mdb"
  ln -sf "${_mplabx_dir}/mplab_platform/bin/projectPackager.sh" "${pkgdir}/usr/bin/mplab_projectPackager"
  ln -sf "${_mplabx_dir}/mplab_platform/bin/prjMakefilesGenerator.sh" "${pkgdir}/usr/bin/mplab_prjMakefilesGenerator"
  ln -sf "${_mplabx_dir}/mplab_platform/bin/mplab_ipe" "${pkgdir}/usr/bin/"
  ln -sf "${_mplabx_dir}/mplab_platform/mplab_ipe/ipecmd.sh" "${pkgdir}/usr/bin/mplab_ipecmd"
  ln -sf "${_mplabcomm_dstdir}/lib/mchplinusbmonitor" "${pkgdir}/etc/.mplab_ide/"

  # Correctly link .so.* -> .so for all libs
  for lib in "${pkgdir}${_mplabx_dir}/mplab_platform/thirdparty/"*.so.*; do
    local dirname=$(dirname "$lib")
    local bname=$(basename "$lib")
    local soname=${bname%.so.*}
    ln -sf "${bname}" "${dirname}/${soname}.so"
  done

  # Fix permissions
  chmod -R og-w "${pkgdir}"
  chmod -x "${pkgdir}/usr/share/icons/"*.png

  # Make lock files world-writable
  for lockfile in mchppnplock mchpsegpnplock; do
    chmod a+w "${pkgdir}/etc/.mplab_ide/${lockfile}"
  done

  # Install license files
  install -Dm 644 "${srcdir}"/LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm 644 "${pkgdir}${_mplabcomm_dstdir}"/MPLABCOMMLicense.txt "${pkgdir}/usr/share/licenses/${pkgname}/MPLABCOMMLicense.txt"

  # Install pacman hook and associated script
  install -Dm 644 "${srcdir}/find-jdk.hook" "${pkgdir}/usr/share/libalpm/hooks/99-mplab-jdk-location.hook"
  install -Dm 755 -t "${pkgdir}/opt/microchip/mplabx/" "${srcdir}/find-jdk.sh"
}
