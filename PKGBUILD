# Maintainer: Yakov Till <yakov.till@gmail.com>
# Contributor: ArkFlame Studios <maintainers@arkflame.dev>

pkgname=flamewm-bin
pkgver=0.2.116
pkgrel=1
pkgdesc='Fast Rust X11 window manager and desktop session, with a preliminary Wayland compositor'
arch=('x86_64')
url='https://wm.arkflame.com'
license=('LGPL-2.0-only' 'MIT' 'LGPL-3.0-or-later' 'GPL-3.0-only')
# bash and python run the session wrappers and the desktop-services companion.
# pam is loaded at runtime by the lock screen, not at link time. mesa provides
# libgbm, systemd-libs provides libudev, dbus provides libdbus-1.
# The X11 renderer and the Wayland compositor resolve Xft, fontconfig, Xrender,
# Xext, Xcursor, Xcomposite, Xdamage, XCB, EGL, GLES and libwayland through
# dlopen, so they never appear as NEEDED entries and are declared here.
# seatd provides libseat, which the Wayland compositor links directly.
depends=(
  'bash'
  'dbus'
  'fontconfig'
  # The .deb is built against a glibc newer than any Arch snapshot; the binaries
  # require GLIBC_2.43 and fail to start against an older one.
  'glibc>=2.43'
  'libdrm'
  'libgcc'
  'libglvnd'
  'libinput'
  'libpulse'
  'libx11'
  'libxcb'
  'libxcomposite'
  'libxcursor'
  'libxdamage'
  'libxext'
  'libxft'
  'libxi'
  'libxkbcommon'
  'libxrender'
  'mesa'
  'pam'
  'python'
  'seatd'
  'systemd-libs'
  'wayland'
  'xorg-xwayland'
)
optdepends=(
  'ark: archive extraction from Explorer'
  'dex: XDG autostart entries'
  'dunst: notification daemon for the session'
  'ffmpeg: screen recording'
  'imagemagick: desktop Convert wheel'
  'kwallet-pam: unlock KWallet at login'
  'libnotify: Explorer notifications'
  'libxkbcommon-x11: nested compositor session inside X11'
  'polkit-kde-agent: authentication agent for privileged actions'
  'ttf-ibm-plex: default interface font (falls back to Noto Sans or DejaVu Sans)'
  'udisks2: mount removable drives from Explorer'
  'xdg-desktop-portal-gtk: fallback portal backend'
  'xdg-desktop-portal-kde: preferred OpenURI and FileChooser portal backend'
  'xdg-utils: open files and links with their default applications'
  'xorg-xprop: deferred XDG autostart after the window manager is ready'
  'xorg-xrandr: display layout settings and restore at login'
)
provides=('flamewm')
# The bundled McMojave cursor theme owns /usr/share/icons/McMojave-cursors,
# which the AUR packages of the same theme also install.
conflicts=('flamewm' 'flamewm-git' 'mcmojave-cursors' 'mcmojave-cursors-git')
# Prebuilt release binaries: upstream strips their symbols, so a -debug package
# would carry no information.
options=('!debug')
backup=('etc/pam.d/flamewm-lock' 'etc/xdg/menus/flamewm-applications.menu')

latestver() {
  local tag
  tag=$(gh api repos/ArkFlame/flamewm/releases/latest --jq '.tag_name')
  # The tag carries a leading v, which pacman sorts below a bare version
  # (0.1.9 > v0.2.5), so only the version proper is reported.
  tag=${tag#v}
  # A bare revision letter sorts below the unlettered release in pacman
  # (0.1.7b < 0.1.7), so report it as a separate version component.
  if [[ $tag =~ ^([0-9]+(\.[0-9]+)*)([a-z])$ ]]; then
    printf '%s.%s\n' "${BASH_REMATCH[1]}" "${BASH_REMATCH[3]}"
  else
    printf '%s\n' "$tag"
  fi
}

# Upstream tags releases vX.Y.Z (0.2.0 onward; bare X.Y.Z before) and hotfixes
# with a revision letter (v0.1.7b), but names the .deb after the base version
# (flamewm_0.1.7_amd64.deb). pkgver stores the revision as a dotted component so
# pacman orders the hotfix after the base release.
if [[ $pkgver =~ ^([0-9]+(\.[0-9]+)*)\.([a-z])$ ]]; then
  _tag=v${BASH_REMATCH[1]}${BASH_REMATCH[3]}
  _debver=${BASH_REMATCH[1]}
else
  _tag=v${pkgver}
  _debver=$pkgver
fi

source=(
  "flamewm-${pkgver}-amd64.deb::https://github.com/ArkFlame/flamewm/releases/download/${_tag}/flamewm_${_debver}_amd64.deb"
  "flamewm-lock.pam::https://raw.githubusercontent.com/ArkFlame/flamewm/${_tag}/packaging/arch/flamewm-lock.pam"
)
sha256sums=('5fcf6a6cf294839acf003a356c7eebf69c261dce16a7c11765d122db6fcc872e'
            '2f9b7a7a8a8583ed40969240ee7d0d42ffba4a44b69a7d241bd60634795a8e84')

package() {
  # The .deb's data member is named after its compression, which upstream
  # changes between releases, so the members are extracted whole into a fresh
  # directory and the payload is matched by prefix. The directory must be fresh:
  # makepkg keeps $srcdir between builds, so a deb whose compression changed
  # would land beside the previous build's member and the glob would hand bsdtar
  # two paths, which it reads as an archive member list.
  local _debdump="${srcdir}/deb"
  rm -rf "${_debdump}"
  mkdir "${_debdump}"
  bsdtar -xf "${srcdir}/flamewm-${pkgver}-amd64.deb" -C "${_debdump}"
  bsdtar -xf "${_debdump}"/data.tar.* -C "${pkgdir}"

  # The .deb stores directories 0775 and data files 0664; Arch expects 0755 and
  # 0644, and pacman -Qkk reports every group-writable directory as altered.
  find "${pkgdir}" -type d -exec chmod 755 {} +
  find "${pkgdir}" -type f -perm -u+x -exec chmod 755 {} +
  find "${pkgdir}" -type f ! -perm -u+x -exec chmod 644 {} +

  # Arch has no /usr/libexec; upstream's own Arch staging relocates to
  # /usr/lib/flamewm and omits FlameDM, whose switch and tmpfiles entry use
  # Debian's /etc/X11/default-display-manager and _greetd account (Arch greetd
  # runs as greeter). Most wrappers derive their directory from BASH_SOURCE, but
  # the session entries, flamewm-startx and flamewm-doctor's package-layout
  # default name the moved paths.
  install -d "${pkgdir}/usr/lib/flamewm"
  mv "${pkgdir}/usr/libexec/flamewm/"* "${pkgdir}/usr/lib/flamewm/"
  rm -rf "${pkgdir}/usr/libexec/flamedm" \
    "${pkgdir}/usr/lib/flamedm" \
    "${pkgdir}/usr/bin/flamedm-switch" \
    "${pkgdir}/usr/lib/systemd/system/flamedm-fallback.service" \
    "${pkgdir}/usr/lib/systemd/system/greetd.service.d" \
    "${pkgdir}/usr/lib/tmpfiles.d/flamedm.conf" \
    "${pkgdir}/usr/share/flamedm" \
    "${pkgdir}/usr/share/doc/flamedm"
  rmdir "${pkgdir}/usr/libexec/flamewm" "${pkgdir}/usr/libexec" \
    "${pkgdir}/usr/lib/tmpfiles.d" "${pkgdir}/usr/lib/systemd/system"
  sed -i 's|/usr/libexec/flamewm/|/usr/lib/flamewm/|' \
    "${pkgdir}/usr/share/xsessions/flamewm.desktop" \
    "${pkgdir}/usr/share/wayland-sessions/flamewm-wayland.desktop" \
    "${pkgdir}/usr/bin/flamewm-startx"
  sed -i -e 's|layout_libexec=/usr/libexec/flamewm|layout_libexec=/usr/lib/flamewm|' \
    -e 's|/usr/bin, /usr/libexec/flamewm and|/usr/bin, /usr/lib/flamewm and|' \
    -e 's|or /usr/libexec/flamewm|or /usr/lib/flamewm|' \
    "${pkgdir}/usr/bin/flamewm-doctor"
  # A package installs /usr/share/flamewm as well, which the doctor otherwise
  # reads as an install.sh --prefix tree and then looks for /usr/libexec/flamewm.
  sed -i 's@ || \[ -d "\$self_prefix/share/flamewm" \]@@' \
    "${pkgdir}/usr/bin/flamewm-doctor"

  # The .deb ships the Debian PAM include layout. Arch has no common-auth, so
  # the service must include system-auth or the lock screen cannot authenticate.
  install -Dm644 "${srcdir}/flamewm-lock.pam" "${pkgdir}/etc/pam.d/flamewm-lock"

  # Only the MIT component needs its text shipped; LGPL-2.0-only, LGPL-3.0-or-later
  # and GPL-3.0-only are provided by the licenses package. The remaining files
  # carry attribution for the bundled Breeze icons, cursors and the MIT renderer.
  local _l="${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "${pkgdir}/usr/share/doc/flamewm/LICENSES/RustWebRender-MIT.txt" \
    "${_l}/RustWebRender-MIT.txt"
  install -Dm644 "${pkgdir}/usr/share/flamewm/assets/cursors/COPYING-ICONS" \
    "${_l}/COPYING-ICONS-cursors"
  install -Dm644 "${pkgdir}/usr/share/flamewm/assets/cursors/AUTHORS" \
    "${_l}/AUTHORS-cursors"
  install -Dm644 "${pkgdir}/usr/share/flamewm/assets/web/breeze/COPYING-ICONS" \
    "${_l}/COPYING-ICONS-breeze"
  install -Dm644 "${pkgdir}/usr/share/doc/flamewm/copyright" "${_l}/copyright"

  local _binary
  for _binary in flamewm flamewm-apps flamewm-session flamewm-desktop flamewm-shell \
                 flamewm-settings flamewm-explorer flamewm-terminal flamewm-screenshot \
                 flamewm-lock flamewm-wayland flamewm-render-x11 flamewm-render-compile \
                 flamewm-render-inspect; do
    [[ -x "${pkgdir}/usr/bin/${_binary}" ]] || {
      echo "flamewm-bin: /usr/bin/${_binary} is missing from the upstream payload" >&2
      return 1
    }
  done
  [[ -d "${pkgdir}/usr/libexec" ]] && {
    echo 'flamewm-bin: payload still installs into /usr/libexec' >&2
    return 1
  }
  if [[ -n "$(find "${pkgdir}/usr" -name '*flamedm*' -print -quit)" ]]; then
    echo 'flamewm-bin: Debian FlameDM wiring is still in the package' >&2
    return 1
  fi
  grep -qx 'auth       include      system-auth' "${pkgdir}/etc/pam.d/flamewm-lock" || {
    echo 'flamewm-bin: PAM service is not the system-auth layout' >&2
    return 1
  }
  grep -q 'WRAPPER=/usr/lib/flamewm/flamewm-session-wrapper' "${pkgdir}/usr/bin/flamewm-startx" || {
    echo 'flamewm-bin: flamewm-startx still names the pre-move wrapper path' >&2
    return 1
  }
  if grep -q '/usr/libexec/flamewm' "${pkgdir}/usr/bin/flamewm-doctor"; then
    echo 'flamewm-bin: flamewm-doctor still names the pre-move libexec path' >&2
    return 1
  fi
  if ! grep -qF 'if [ -d "$self_prefix/libexec/flamewm" ]; then' "${pkgdir}/usr/bin/flamewm-doctor"; then
    echo 'flamewm-bin: flamewm-doctor still treats /usr/share/flamewm as a prefix-install marker' >&2
    return 1
  fi
}
