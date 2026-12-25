# Maintainer: AscendLiu <ascendliu@qq.com>
# Maintainer: Yakov Till <yakov.till@gmail.com>

pkgname=computer-use-linux-bin
_pkgname=computer-use-linux
pkgver=0.7.76
pkgrel=1
pkgdesc='Linux desktop control over MCP — AT-SPI accessibility tree, multi-compositor window targeting (GNOME, KWin, Hyprland, i3, COSMIC), screencast portal screenshots, and ydotool input synthesis. Wayland-first, X11 best-effort.'
arch=('x86_64' 'aarch64')
url='https://github.com/agent-sh/computer-use-linux'
license=('MIT')
# Upstream release binaries are already stripped; makepkg's strip would only
# rewrite the ELF container, so the installed files would no longer be the bytes
# upstream publishes a .sha256 for.
options=('!strip' '!debug')
# at-spi2-core is reached over the session bus rather than linked, so it cannot
# appear in the binaries' dynamic dependencies; the accessibility tree is a core
# feature, not an extra. ydotool is required by the ydotoold unit below.
depends=(
  'glibc'
  'at-spi2-core'
  'ydotool'
)
optdepends=(
  'gnome-shell: GNOME Shell extension for window listing/focus'
  'grim: screenshots on wlroots compositors'
  'gnome-screenshot: screenshot fallback for background sessions'
  'wtype: text input on wlroots compositors'
  'xdotool: keyboard input on X11 sessions'
  'xorg-xprop: window PID hydration on X11'
  'wmctrl: window management on generic X11/EWMH'
  'kscreen: touchscreen rotation for scroll on KDE Wayland'
  'kconfig: KWin tablet settings for pen and touch input'
  'libnotify: completion notifications with COMPUTER_USE_LINUX_NOTIFY_ON_COMPLETE'
  'nodejs: the js REPL tools'
  'java-atk-wrapper-openjdk: accessibility for Java Swing apps, enabled with JAVA_TOOL_OPTIONS=-Djavax.accessibility.assistive_technologies=org.GNOME.Accessibility.AtkWrapper'
)
install="${_pkgname}.install"

_gh="https://github.com/agent-sh/${_pkgname}/releases/download/v${pkgver}"
_uuid=computer-use-linux@avifenesh.dev

source=("${_pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz"
        "ydotoold.service")
sha256sums=('2a3cc7449392ff0808cfb0a11482d6f738501e77fdc8cf0f37c8ed725679c727'
            '4cdc91505f77b2d8897015b8dbbdb3d5704ae4b9727e891d2a2c3fac180bc51b')
sha256sums_x86_64=('87defa95274931f164788ffffadb9a471ce7b54f5b21c9f3d6b2df7097d58f06' '19dd5a3b8f5b0f6b00e728adeaf83251affcdcbb655321753f6f05b7f8fe06ff' 'f76c3a50f671b75b2cfdfa85079cc51d62addec7929d13f56fd73a9fec7ad063')
sha256sums_aarch64=('ee5cbfcd1bbce6d2cc2a0e4021f3b23e5d426d314a017553197f2685b8ebab17' '71823de6e9173faf62917c903db666f559599fe22a3177d95279562bcefa96b8' 'b508e03e31bfb9cdd9ac40ca08eac62a1e83b6451c56ab7dc8c8d4d17830f3db')

source_x86_64=(
  "${_pkgname}::${_gh}/${_pkgname}-x86_64-unknown-linux-gnu"
  "${_pkgname}-cosmic::${_gh}/${_pkgname}-cosmic-x86_64-unknown-linux-gnu"
  "${_pkgname}-indicator::${_gh}/${_pkgname}-indicator-x86_64-unknown-linux-gnu"
)

source_aarch64=(
  "${_pkgname}::${_gh}/${_pkgname}-aarch64-unknown-linux-gnu"
  "${_pkgname}-cosmic::${_gh}/${_pkgname}-cosmic-aarch64-unknown-linux-gnu"
  "${_pkgname}-indicator::${_gh}/${_pkgname}-indicator-aarch64-unknown-linux-gnu"
)

latestver() {
  curl -fsSL "https://api.github.com/repos/agent-sh/${_pkgname}/releases/latest" |
    sed -nE 's/.*"tag_name": *"v?([0-9A-Za-z._]+)".*/\1/p'
}

package() {
  cd "${srcdir}"

  install -Dm755 "${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"
  install -Dm755 "${_pkgname}-cosmic" "${pkgdir}/usr/bin/${_pkgname}-cosmic"
  install -Dm755 "${_pkgname}-indicator" "${pkgdir}/usr/bin/${_pkgname}-indicator"

  install -Dm644 "ydotoold.service" "${pkgdir}/usr/lib/systemd/user/ydotoold.service"

  local ext_uuid="${_uuid}"
  local ext_dir="${pkgdir}/usr/share/gnome-shell/extensions/${ext_uuid}"
  install -Dm644 "${_pkgname}-${pkgver}/gnome-shell-extension/${ext_uuid}/metadata.json" "${ext_dir}/metadata.json"
  install -Dm644 "${_pkgname}-${pkgver}/gnome-shell-extension/${ext_uuid}/extension.js" "${ext_dir}/extension.js"

  install -Dm644 "${_pkgname}-${pkgver}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}
