# Maintainer: AscendLiu <ascendliu@qq.com>
# Maintainer: Yakov Till <yakov.till@gmail.com>

pkgname=computer-use-linux-bin
_pkgname=computer-use-linux
pkgver=0.7.81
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
sha256sums=('c1d466e394a462975b62a26f0ac48316cbc7dd554d9e3cc15a42cb601c86a33e'
            '4cdc91505f77b2d8897015b8dbbdb3d5704ae4b9727e891d2a2c3fac180bc51b')
sha256sums_x86_64=('c22f62f882670f43108389b9054eeeadbe0f558c17e43e82f8ecc36804a7e72e' '56d91668b8a2abda33cb64a272e7eea30d4ce49b808894f69757c9eed8d5548b' 'eebbc3115cfeb622ef4390ca6edcfd304dc8bda528225f197ae48271dbb48ab1')
sha256sums_aarch64=('197d6c10be01b589ed523867f4bc146eda5cf0c4cf51671ae32315f786f7e468' '32abf1dd56d3d4f7dd4ee4d3b7dd8779381d1ddeebd23dd7e3e7d88b34de88e7' '7e62a486ceccd3966c9ce437bb816d8349093a7de5adeea7e270f5413f43afce')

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
