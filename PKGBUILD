# Maintainer: AscendLiu <ascendliu@qq.com>
# Maintainer: Yakov Till <yakov.till@gmail.com>

pkgname=computer-use-linux-bin
_pkgname=computer-use-linux
pkgver=0.7.77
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
sha256sums=('9f563ddf381c2f537c756b25dcfced5f8ca7e68ad77bd9ba4097c596e83c26da'
            '4cdc91505f77b2d8897015b8dbbdb3d5704ae4b9727e891d2a2c3fac180bc51b')
sha256sums_x86_64=('9a7cdbb44b342e3031893756e4f3380a3227f59a27a1bcecdd11f4ec1db1cd88' '164b610de8e747e53aa06131468837b938a6a5b40f2d90ac1e0989784689b10f' 'e9eb7c6085a2bfe6ba1cfc00a25a0b5e06f166340dd05634966dc1251c610b03')
sha256sums_aarch64=('c2f8a2b2269782af58c5b761f700cd09d0a9ca7776437093e1f93d144ff94502' '41e561fd584bd538d0c6ade345db4c1229d532397d761e782561981c52c006c3' '25484604e7246d4eb572b26f0a54456f6eb1d31984d8fb86eaf1a05ce4eb428b')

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
