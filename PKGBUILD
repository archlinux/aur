# Maintainers: thadah
pkgname="synergy4-dragon-beta-bin"
pkgver="4.1.0"
pkgrel="2"
pkgdesc="Synergy 4 Dragon Beta shares one keyboard and mouse across computers."
url="https://symless.com/synergy"
license=('custom:Proprietary')
arch=("x86_64")
conflicts=('synergy4-dragon-beta-bin' 'synergy-dragon-alpha-bin')
depends=(
  'gdk-pixbuf2' 
  'glib2' 
  'glibc' 
  'gtk3'
  'libei'
  'libgcc'
  'libsoup3'
  'libstdc++'
  'libx11'
  'libxext'
  'libxi'
  'libxinerama'
  'libxkbcommon'
  'libxkbfile'
  'libxrandr'
  'libxtst'
  'openssl'
  'qt6-base>=6.12'
  'webkit2gtk-4.1'
)
options=("!strip")
install="synergy-dragon.install"
# Anonymous download permalink provided by Symless
_permalink="https://email.mg.symless.com/c/eJxMjj1PwzAUAH-Ns1HZ7zn-GDw0gggJECBRqXSzXqw2JbEj2xTCr0d0Yry75QYHPgjTBCe0EdAqbXRzcgSDIkNGWC-EFzRwoFaRJm81tzo0owMOiisB3CJyvbHEEbHVEAhRKmSSz8dNWecplLKhNDeTO9W6FIZbBj2D_l-7Ugz5uDLo_TIy6If0Fafkhz9BFEph2Nf0ESLDW3l4PEO8ed6_bA_nRcLr2hHa9odqd6fu3_P-8-nte_fQiXbXZHcJMWWDRgKT3Gdf8xivQxcHvwEAAP__hk5M-A"

_pkgfile="synergy-dragon-${pkgver}-linux-arch-x86_64.pkg.tar.zst"
source=("symless://download/${_pkgfile}")
sha256sums=('6aceec4dfb47ee4b68707d5c5dbe748e37e0f77c30746e07b15ed9e94f6a18e1')
noextract=("${_pkgfile}")

# man makepkg.conf
DLAGENTS+=('symless::/usr/bin/bash -c _prepare')
export _pkgfile _permalink srcdir
_prepare() {
  curl -fsSL -c "${srcdir}/cookies.txt" -o /dev/null "$_permalink"
  curl -fsSL -b "${srcdir}/cookies.txt" -o "${srcdir}/page.html" \
    "https://symless.com/synergy/download/package/synergy-dragon/arch-linux/${_pkgfile}"

  local token
  token=$(grep -oP '(?<=\\"token\\":\\")[^\\"]+' "${srcdir}/page.html" | head -n1)
  rm -f "${srcdir}/cookies.txt" "${srcdir}/page.html"
  if [[ -z "$token" ]]; then
    echo "Failed to get download token. The permalink may have expired."
    return 1
  fi

  echo "Downloading .pkg.tar.zst file with permalink token..."
  curl -fsSL -o "${_pkgfile}" "https://symless.com/synergy/api/download/${_pkgfile}?token=${token}"
}
export -f _prepare

package() {
  # Extract the .tar.zst file and repackage as is
  bsdtar -xpf "${srcdir}/${_pkgfile}" -C "${pkgdir}" --exclude='.PKGINFO' --exclude='.MTREE' --exclude='.BUILDINFO' --exclude='.INSTALL'
}

