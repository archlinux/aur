# Maintainer: Dreamink0 <Dream_ink@qq.com>
pkgname=vrcs-bin
pkgver=0.4.11
pkgrel=1
pkgdesc="Real-time caption, translation, learning and AI tool for VRChat"
arch=('x86_64')
url="https://github.com/Dreaminko/VRCS"
license=('AGPL-3.0-only')
provides=('vrcs')
conflicts=('vrcs')
depends=(
  'cairo'
  'dbus'
  'gcc-libs'
  'gdk-pixbuf2'
  'glib2'
  'glibc'
  'gtk3'
  'hicolor-icon-theme'
  'libayatana-appindicator'
  'libpipewire'
  'libsoup3'
  'opus'
  'polkit'
  'vulkan-icd-loader'
  'webkit2gtk-4.1'
)
optdepends=(
  'noto-fonts-cjk: CJK subtitle font rendering'
  'openxr: OpenXR VR overlay support'
  'org.freedesktop.secrets: system keyring credential storage'
  'xdg-desktop-portal: desktop OCR, vision capture and global shortcuts'
  'xdg-utils: opening external links and log directories'
)
options=('!strip' '!debug')
_deb="VRCS-${pkgver}-linux-x86_64.deb"
noextract=("${_deb}")
source=("${_deb}::${url}/releases/download/${pkgver}/${_deb}")
sha256sums=('f3cc107251f5074502dbbc564058bc0019a3ec031913480c912075b54b820680')

package() {
  local data_tar
  data_tar="$(bsdtar -tf "${srcdir}/${_deb}" | grep -m1 '^data\.tar\.')"
  if [[ -z "${data_tar}" ]]; then
    echo "error: data.tar.* not found inside ${_deb}" >&2
    return 1
  fi

  bsdtar -xOf "${srcdir}/${_deb}" "${data_tar}" | bsdtar --no-same-owner -xf - -C "${pkgdir}"

  chmod 0755 "${pkgdir}/usr/bin/vrcs-desktop"
  if [[ -d "${pkgdir}/usr/lib/vrcs" ]]; then
    chmod 0755 "${pkgdir}/usr/lib/vrcs"
  fi
  chmod 0644 "${pkgdir}/usr/share/polkit-1/actions/app.vrcs.network-capture.policy"

  local license_dir="${pkgdir}/usr/share/licenses/${pkgname}"
  local f
  for f in LICENSE THIRD_PARTY_NOTICES.md; do
    if [[ -f "${pkgdir}/usr/share/licenses/vrcs/${f}" ]]; then
      install -Dm644 "${pkgdir}/usr/share/licenses/vrcs/${f}" "${license_dir}/${f}"
      rm -f "${pkgdir}/usr/share/licenses/vrcs/${f}"
    elif [[ -f "${pkgdir}/usr/lib/VRCS/${f}" ]]; then
      install -Dm644 "${pkgdir}/usr/lib/VRCS/${f}" "${license_dir}/${f}"
    fi
  done
  rmdir --ignore-fail-on-non-empty "${pkgdir}/usr/share/licenses/vrcs" 2>/dev/null || true
}
