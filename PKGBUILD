# Maintainer: Himalian <Himalian9227@proton.me>, phucvinh57 <npvinh0507@gmail.com>
pkgname=biopass-bin
pkgver=2.1.1
pkgrel=1
pkgdesc="An alternative to Windows Hello/Howdy"
arch=('x86_64' 'aarch64')
url="https://github.com/phucvinh57/biopass"
license=('MIT')
depends=('fprintd' 'webkit2gtk-4.1' 'gtk3' 'hicolor-icon-theme' 'gst-plugins-good' 'pam' 'libjpeg-turbo' 'libyaml' 'libglvnd' 'polkit' 'tpm2-tss' 'libxcrypt-compat')
optdepends=('trousers: TPM 1.2 keyring fallback (tcsd)')
makedepends=('patchelf')
provides=('biopass')
conflicts=('biopass')
sha256sums_x86_64=('b3243c22d395bf2a82fb814b2c54d7eaa4634f7999ea4c2e5288beaa98a5e928')
sha256sums_aarch64=('5078cc94c6795d118686266f99f28efc426a74c51e731af0996fc33c553b0b3e')
_apt_pool="https://packages.phucvinh57.dev/biopass/apt/pool/main/b/biopass"
source_x86_64=("biopass_${pkgver}_amd64.deb::${_apt_pool}/${sha256sums_x86_64[0]}/biopass_${pkgver}_amd64.deb")
source_aarch64=("biopass_${pkgver}_arm64.deb::${_apt_pool}/${sha256sums_aarch64[0]}/biopass_${pkgver}_arm64.deb")
options=(!strip !debug)
install=biopass-bin.install

prepare() {
  local deb_file
  case "${CARCH}" in
    x86_64) deb_file="biopass_${pkgver}_amd64.deb" ;;
    aarch64) deb_file="biopass_${pkgver}_arm64.deb" ;;
    *) printf 'Unsupported architecture: %s\n' "${CARCH}" >&2; return 1 ;;
  esac

  # The data member is data.tar.gz or data.tar.zst, depending on the dpkg that
  # packed the deb. bsdtar reads the deb and finds the compression itself.
  bsdtar -xOf "${deb_file}" 'data.tar.*' | bsdtar -xf -
}

package() {
  local helper_path

  # Handle /usr/local if it exists (moving to /usr)
  if [ -d usr/local ]; then
    cp -a usr/local/* usr/
    rm -rf usr/local
  fi
  
  # Install standard /usr hierarchy
  cp -a usr "${pkgdir}/"

  # Install PAM module (moved from /lib/security to /usr/lib/security)
  if [ -d lib/security ]; then
    install -d "${pkgdir}/usr/lib/security"
    install -m755 lib/security/*.so "${pkgdir}/usr/lib/security/"
  fi

  # Install configuration files in /etc
  if [ -d etc ]; then
    cp -a etc "${pkgdir}/"
    find "${pkgdir}/etc" -type f -exec chmod 644 {} +
  fi

  helper_path="${pkgdir}/usr/bin/biopass-helper"
  if [ ! -f "${helper_path}" ]; then
    printf 'Expected helper binary missing: %s\n' "${helper_path}" >&2
    return 1
  fi

  # Published bundles may embed CI build paths in RUNPATH. Replace them with the
  # packaged native lib location used by the helper, face libs, and the bundled
  # (pinned-version) libcamera.
  patchelf --set-rpath /usr/lib/biopass "${helper_path}"
  for so_file in "${pkgdir}"/usr/lib/biopass/libbiopass_*.so "${pkgdir}"/usr/lib/biopass/libcamera*.so*; do
    patchelf --set-rpath /usr/lib/biopass "${so_file}"
  done
}
