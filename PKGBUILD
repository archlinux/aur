# Maintainer: duanluan <duanluan@outlook.com>

pkgname=codex-plus-plus-bin
_pkgname=codex-plus-plus
pkgver=2.9.13
pkgrel=1
pkgdesc='Codex++ unified desktop manager and local gateway for AI coding agents (prebuilt binary)'
arch=('x86_64' 'aarch64')
url='https://github.com/BigPizzaV3/CodexPlusPlus'
license=('AGPL-3.0-only')
depends=(
  'alsa-lib'
  'dbus'
  'gcc-libs'
  'glib2'
  'gtk3'
  'hicolor-icon-theme'
  'libayatana-appindicator'
  'libsoup3'
  'openssl'
  'sqlite'
  'webkit2gtk-4.1'
)
provides=("codex-plus-plus=${pkgver}")
# 只与旧版 1.2.x 桥接包冲突；1:2.9.12 起 codex-plus-plus 是指向本包的过渡包，不能冲突
conflicts=('codex-plus-plus<1:2.9.12')
options=('!strip' '!debug')
source_x86_64=("CodexPlusPlus-${pkgver}-linux-x86_64.pkg.tar.zst::https://github.com/BigPizzaV3/CodexPlusPlus/releases/download/v${pkgver}/CodexPlusPlus-${pkgver}-linux-x86_64.pkg.tar.zst")
source_aarch64=("CodexPlusPlus-${pkgver}-linux-arm64.deb::https://github.com/BigPizzaV3/CodexPlusPlus/releases/download/v${pkgver}/CodexPlusPlus-${pkgver}-linux-arm64.deb")
noextract=(
  "CodexPlusPlus-${pkgver}-linux-x86_64.pkg.tar.zst"
  "CodexPlusPlus-${pkgver}-linux-arm64.deb"
)
sha256sums_x86_64=('9e6935b1b8f1694d959207bad02e83d3509a63e86b4d1f98d50f94f62f887e0e')
sha256sums_aarch64=('0c059d7bfb6aab8aec72897cc4168345db2299a06e3e67bde1147fb63f581d8a')

package() {
  case "${CARCH}" in
    x86_64)
      # 上游已直接在 Arch 容器里打出原生 pacman 包，只提取 usr/，跳过包内自带的 .PKGINFO/.MTREE 等元数据
      bsdtar -C "${pkgdir}" \
        -xf "${srcdir}/CodexPlusPlus-${pkgver}-linux-x86_64.pkg.tar.zst" \
        usr
      if [[ -f "${pkgdir}/usr/share/licenses/${_pkgname}/LICENSE" ]]; then
        install -Dm644 "${pkgdir}/usr/share/licenses/${_pkgname}/LICENSE" \
          "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
        rm -rf "${pkgdir}/usr/share/licenses/${_pkgname}"
      fi
      ;;
    aarch64)
      local extract_dir="${srcdir}/deb-extract"
      local data_archives

      rm -rf "${extract_dir}"
      install -dm755 "${extract_dir}"
      bsdtar -C "${extract_dir}" -xf "${srcdir}/CodexPlusPlus-${pkgver}-linux-arm64.deb"

      data_archives=("${extract_dir}"/data.tar.*)
      if (( ${#data_archives[@]} != 1 )) || [[ ! -f "${data_archives[0]}" ]]; then
        printf 'unable to locate the Debian data archive\n' >&2
        return 1
      fi
      bsdtar -C "${pkgdir}" -xf "${data_archives[0]}"

      if [[ -f "${pkgdir}/usr/share/doc/${_pkgname}/LICENSE" ]]; then
        install -Dm644 "${pkgdir}/usr/share/doc/${_pkgname}/LICENSE" \
          "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
        rm -f "${pkgdir}/usr/share/doc/${_pkgname}/LICENSE"
      fi
      ;;
    *)
      printf 'unsupported architecture: %s\n' "${CARCH}" >&2
      return 1
      ;;
  esac
}
