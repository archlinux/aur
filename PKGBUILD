# Maintainer: Scott Marshall <marshals@gmail.com>
# Contributor: Catriel Müller <catriel at gmail dot com>
pkgname=synergy1-bin
pkgver=1.22.4
pkgrel=2
pkgdesc="Keyboard and mouse sharing solution. Synergy allows you to share one mouse and keyboard between multiple computers. Work seamlessly across Windows, macOS and Linux."
arch=('x86_64')
url="https://symless.com/synergy"
license=('custom:Proprietary')
depends=(
  'glibc'
  'hicolor-icon-theme'
  'libei'
  'libportal'
  'libx11'
  'libxext'
  'libxi'
  'libxinerama'
  'libxkbfile'
  'libxrandr'
  'libxtst'
  'openssl'
  'qt6-base>=6.12.0'
)
conflicts=(
  'synergy'
  'synergy1-bin'
  'synergy-git'
  'synergy-1.6'
  'synergy2-bin'
  'synergy3-bin'
  'synergy3-beta-bin'
)
options=('!strip' '!emptydirs')

# Anonymous download permalink provided by Symless
_permalink="https://email.mg.symless.com/c/eJxMjj1PwzAUAH-Ns1HZ7zn-GDw0gggJECBRqXSzXqw2JbEj2xTCr0d0Yry75QYHPgjTBCe0EdAqbXRzcgSDIkNGWC-EFzRwoFaRJm81tzo0owMOiisB3CJyvbHEEbHVEAhRKmSSz8dNWecplLKhNDeTO9W6FIZbBj2D_l-7Ugz5uDLo_TIy6If0Fafkhz9BFEph2Nf0ESLDW3l4PEO8ed6_bA_nRcLr2hHa9odqd6fu3_P-8-nte_fQiXbXZHcJMWWDRgKT3Gdf8xivQxcHvwEAAP__hk5M-A"

_pkgfile="synergy_${pkgver}_arch-linux_x86_64.pkg.tar.zst"
source=("symless://download/${_pkgfile}")
sha256sums=('e4375b986495620f695f16a6ec7fe58bcac4af08a50bd673b58c5ea99c534f1a')
noextract=("${_pkgfile}")

# man makepkg.conf
DLAGENTS+=('symless::/usr/bin/bash -c _prepare')
export _pkgfile _permalink srcdir
_prepare() {
  curl -fsSL -c "${srcdir}/cookies.txt" -o /dev/null "$_permalink"
  curl -fsSL -b "${srcdir}/cookies.txt" -o "${srcdir}/page.html" \
    "https://symless.com/synergy/download/package/synergy-personal-v1/arch-linux/${_pkgfile}"

  local token
  token=$(grep -oP '(?<=\\"token\\":\\")[^\\"]+' "${srcdir}/page.html" | head -n1)
  rm -f "${srcdir}/cookies.txt" "${srcdir}/page.html"
  if [[ -z "$token" ]]; then
    echo "Failed to obtain download token; the permalink may have expired."
    return 1
  fi

  curl -fsSL -o "${srcdir}/${_pkgfile}" \
    "https://symless.com/synergy/api/download/${_pkgfile}?token=${token}"
}
export -f _prepare

package() {
  # Extract the .tar.zst file and repackage as is
  bsdtar -xpf "${srcdir}/${_pkgfile}" -C "${pkgdir}" --exclude='.PKGINFO' --exclude='.MTREE' --exclude='.BUILDINFO' --exclude='.INSTALL'
}
