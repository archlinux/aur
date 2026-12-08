# Maintainer: Franck Duriez
#
# Microchip Libero SoC Design Suite: FPGA tools for PolarFire, PolarFire SoC, SmartFusion2,
# IGLOO2 and RTG4, with Synplify Pro ME, FlashPro Express / SmartDebug and the IP MegaVault.
#
# The installer is not redistributable and needs a myMicrochip account.  Download the
# "Linux Full Installer" (offline zip) from Microchip's FPGA Download Software page,
# Libero SoC Design Suite > Latest Software > Linux Installers, put it next to this PKGBUILD,
# check its SHA256 against the download page, then run makepkg.
#
# Since 2026.1 the installer is a Qt Installer Framework binary (no more InstallAnywhere /
# response file).  It is driven headless here: --root, --accept-licenses, --accept-messages,
# --confirm-command, `install <components>`, TargetDir=/CommonDir= key=value arguments.
# The vendor's .sh wrapper bundles old libraries (libmount, libblkid, ...) that break against
# Arch's libgio, so the .bin is run directly with only the one library Arch lacks (libpng15),
# taken from the wrapper's own embedded payload.
#
# A license is needed to run Libero (free Silver or paid Gold/Platinum, tied to this machine's
# MAC address): see the post-install message.

pkgname=libero-soc
pkgver=2026.1
pkgrel=5
pkgdesc="Microchip Libero SoC Design Suite (FPGA tools for PolarFire and other Microchip FPGAs)"
arch=('x86_64')
url="https://www.microchip.com/en-us/products/fpgas-and-plds/fpga-and-soc-design-tools/fpga/libero-software-later-versions"
license=('LicenseRef-Microchip-proprietary')
# OpenMotif and X11 libraries: required by Microchip (installation guide DS50003561C, sec. 6.1).
# libxml2-legacy: libero_bin links libxml2.so.2 (Arch's libxml2 now ships .so.16).
# lib32-*: the FlexLM utilities in Designer/bin (lmhostid, lmutil, actlmgrd) are 32-bit (multilib).
depends=('openmotif' 'libx11' 'libxext' 'libxrender' 'libxtst' 'libxi' 'libxft' 'fontconfig'
         'freetype2' 'libpng' 'zlib' 'glib2' 'glibc' 'libxml2-legacy' 'lib32-glibc' 'lib32-gcc-libs'
         'ca-certificates'
         # 32-bit tools in Designer/binfp: fpbitgen/rwnetlist (bitstream), jobmgr (programming jobs)
         'lib32-zlib' 'lib32-libx11' 'lib32-libxext' 'lib32-libxrender' 'lib32-libsm'
         'lib32-libice' 'lib32-fontconfig' 'lib32-freetype2' 'lib32-glib2')
makedepends=('libarchive' 'unzip')
optdepends=('xorg-fonts-misc: X11 bitmap fonts if the GUI shows missing glyphs')
options=('!strip' '!debug' 'staticlibs')
install=libero-soc.install
_installer="libero_soc_${pkgver}_offline_lin.zip"
_dir="Libero_SoC_${pkgver}_offline_lin"
# Components offered by the installer: Libero_SoC Program_Debug MegaVault PFSoC_MSS_Configurator
# RPS SmartHLS.  RPS needs root drivers; add PFSoC_MSS_Configurator / SmartHLS if you need them.
# --no-default-installations keeps SmartHLS (a default component, 4 GB) out unless listed here.
_components=(Libero_SoC Program_Debug MegaVault)
source=("local://${_installer}"
        'libero-soc.sh'
        'libero-lmgrd.service'
        'libero-lmgrd.conf'
        'libero-soc.tmpfiles'
        'libero-install-license')
noextract=("${_installer}")
sha256sums=('SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP'
            'SKIP')

_prefix="/opt/microchip/Libero_SoC_v${pkgver}"
_common="/opt/microchip/common"

prepare() {
  rm -rf "${srcdir}/${_dir}" "${srcdir}/libs"
  bsdtar -xf "${srcdir}/${_installer}" -C "${srcdir}"

  # Pull libpng15 out of the wrapper's embedded payload (base64 zip between the heredoc markers).
  local _sh="${srcdir}/${_dir}/${_dir}.sh" _a _b
  _a=$(grep -an "^base64 -d <<'EOF'" "${_sh}" | head -n1 | cut -d: -f1)
  _b=$(grep -an '^EOF$' "${_sh}" | head -n1 | cut -d: -f1)
  [[ -n "${_a}" && -n "${_b}" ]] || { echo "Unexpected installer wrapper layout" >&2; return 1; }
  sed -n "$((_a + 1)),$((_b - 1))p" "${_sh}" | base64 -d > "${srcdir}/payload.zip"
  mkdir -p "${srcdir}/libs"
  unzip -qo "${srcdir}/payload.zip" 'libpng15*' -d "${srcdir}/libs"
  rm -f "${srcdir}/payload.zip"
}

package() {
  cd "${srcdir}/${_dir}"
  export HOME="${srcdir}/home" TMPDIR="${srcdir}/tmp"
  mkdir -p "${HOME}" "${TMPDIR}"

  # Prepend (don't replace) LD_LIBRARY_PATH: fakeroot relies on it to preload libfakeroot.
  LD_LIBRARY_PATH="${srcdir}/libs${LD_LIBRARY_PATH:+:${LD_LIBRARY_PATH}}" ./"${_dir}.bin" \
    --cp "${srcdir}/cache" --platform minimal \
    --root "${pkgdir}${_prefix}" \
    --accept-licenses --accept-messages --confirm-command --no-size-checking \
    --no-default-installations \
    install "${_components[@]}" \
    TargetDir="${pkgdir}${_prefix}" CommonDir="${pkgdir}${_common}" LINUX_NO_SHORTCUTS=true

  [[ -d "${pkgdir}${_prefix}" ]] || { echo "Installer did not create ${_prefix}" >&2; return 1; }

  # pacman owns updates and removal: drop the Qt maintenance tool and the installer bookkeeping,
  # which also hold build paths ($srcdir cache, $pkgdir root).
  ( cd "${pkgdir}${_prefix}" && rm -rf maintenancetool maintenancetool.dat maintenancetool.ini \
      maintenancetool.sh installer.dat installerResources network.xml components.xml \
      InstallationLog.txt )
  rmdir --ignore-fail-on-non-empty "${pkgdir}${_common}" 2>/dev/null || true

  # A few help images carry an em dash in their names, which bsdtar refuses to archive under
  # makepkg's C locale.  Rename them to ASCII and patch the help pages that reference them.
  local _f
  while IFS= read -r -d '' _f; do
    mv "${_f}" "${_f//—/-}"
  done < <(find "${pkgdir}${_prefix}" -name '*—*' -print0)
  grep -rlIZ -e 'Debug_TRANSCEIVER—Optimize' -e 'Debug_TRANSCEIVER%E2%80%94Optimize' \
      "${pkgdir}${_prefix}" 2>/dev/null \
    | xargs -0 -r sed -i -e 's/Debug_TRANSCEIVER—Optimize/Debug_TRANSCEIVER-Optimize/g' \
                         -e 's/Debug_TRANSCEIVER%E2%80%94Optimize/Debug_TRANSCEIVER-Optimize/g'

  # The launcher only knows RHEL/Alma/Ubuntu.  On anything else it puts the bundled RHEL
  # libstdc++ first in LD_LIBRARY_PATH, which is too old for Arch's libicu (GLIBCXX_3.4.30).
  # Treat Arch like Ubuntu 24, the branch that uses the system libstdc++.
  local _v
  for _v in "${pkgdir}${_prefix}"/{Libero_SoC/Designer,Program_Debug}/bin64/actel_setup_vars_nomotif; do
    [[ -f ${_v} ]] || continue
    sed -i '/^isubuntu24()$/,/^}$/ s|^  res=`cat /etc/issue|  [ -f /etc/arch-release ] \&\& return 0\n&|' "${_v}"
    grep -q 'arch-release' "${_v}" || { echo "ERROR: could not patch ${_v}" >&2; return 1; }
  done

  # The installer writes absolute paths into scripts and config files: drop the $pkgdir prefix
  # from text files.  Binaries are left untouched; warn if any still references the build dir.
  grep -rlI --null "${pkgdir}" "${pkgdir}/opt" 2>/dev/null | xargs -0 -r sed -i "s|${pkgdir}||g"
  if grep -rl "${pkgdir}" "${pkgdir}/opt" 2>/dev/null | head -n1 | grep -q .; then
    echo "WARNING: some binary files still reference \$pkgdir." >&2
  fi

  install -Dm644 "${srcdir}/libero-soc.sh" "${pkgdir}/etc/profile.d/libero-soc.sh"
  sed -i "s|@PREFIX@|${_prefix}|g" "${pkgdir}/etc/profile.d/libero-soc.sh"
  install -Dm644 "${srcdir}/libero-lmgrd.service" "${pkgdir}/usr/lib/systemd/system/libero-lmgrd.service"
  install -Dm644 "${srcdir}/libero-lmgrd.conf" "${pkgdir}/etc/conf.d/libero-lmgrd"
  install -Dm644 "${srcdir}/libero-soc.tmpfiles" "${pkgdir}/usr/lib/tmpfiles.d/libero-soc.conf"
  install -Dm755 "${srcdir}/libero-install-license" "${pkgdir}/usr/bin/libero-install-license"
  sed -i "s|@PREFIX@|${_prefix}|g" "${pkgdir}/usr/bin/libero-install-license"
  sed -i "s|@PREFIX@|${_prefix}|g" "${pkgdir}/etc/conf.d/libero-lmgrd"
  install -dm755 "${pkgdir}/opt/microchip/license"

  # FlexLM license daemons are often linked against the LSB loader, which no Arch or AUR
  # package provides.  Point it at the glibc loader.
  install -dm755 "${pkgdir}/usr/lib"
  ln -s ld-linux-x86-64.so.2 "${pkgdir}/usr/lib/ld-lsb-x86-64.so.3"

  # Libero's IP catalogue download (libcurl) hard-codes the RHEL CA bundle path; without it
  # every core download fails ("error setting certificate verify locations") and cores that
  # are missing from the offline MegaVault (e.g. the IGLOO2 CCC) can't be fetched.
  install -dm755 "${pkgdir}/etc/pki/tls/certs"
  ln -s /etc/ssl/certs/ca-certificates.crt "${pkgdir}/etc/pki/tls/certs/ca-bundle.crt"
}
