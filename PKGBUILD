# Maintainer: Bink

pkgname=signal-desktop-git
_pkgname=Signal-Desktop
pkgver=8.42.0.alpha.1.r56.g2ad75a9dd5
pkgrel=1
pkgdesc="Signal Private Messenger for Linux"
license=('AGPL-3.0-only')
arch=('x86_64' 'aarch64')
url="https://signal.org"
install="${pkgname}.install"
provides=('signal-desktop')
conflicts=('signal-desktop')
depends=(
  'alsa-lib' 'libasound.so'
  'at-spi2-core' 'libatk-bridge-2.0.so'
  'cairo' 'libcairo.so'
  'dbus' 'libdbus-1.so'
  'expat' 'libexpat.so'
  'glib2' 'libgio-2.0.so'
  'glibc'
  'gtk3'
  'hicolor-icon-theme'
  'libcups'
  'libdrm'
  'libgcc'
  'libnotify'
  'libpulse'
  'libstdc++' 'libstdc++.so'
  'libx11'
  'libxcb'
  'libxcomposite'
  'libxdamage'
  'libxext'
  'libxfixes'
  'libxkbcommon' 'libxkbcommon.so'
  'libxrandr'
  'mesa'
  'nspr'
  'nss'
  'pango' 'libpango-1.0.so'
  'systemd-libs' 'libudev.so'
)
makedepends=(
  'git'
  'git-lfs'
  'libxcrypt-compat'
  'node-gyp'
  'nodejs'
  'npm'
  'pnpm'
  'python'
  'jq'
)
optdepends=('xdg-desktop-portal: Screensharing with Wayland')
source=(
  "git+https://github.com/signalapp/${_pkgname}.git"
  "signal.desktop"
  "${pkgname}.sh"
)
sha256sums=('SKIP'
            'bf388df4b5bbcab5559ebbf220ed4748ed21b057f24b5ff46684e3fe6e88ccce'
            '37701c610829ea3d0ae984b468ef83870fb75358396feb85b5f13f69cdbf1e68')
b2sums=('SKIP'
        'ffb8f7bab4fd84aacf13e7b6d2835daf449b6650b4b3fa723456792ba7fb6cae352928fea11cb030510d558ce30036ff5a1513444f067b94c7fff0158b4f2265'
        '3b52b3e8530652472560fbc83f709cd1377210098c81b84cb9b14a985fbfcb349897843bb995cb772de31568517e038b497277b2fddca18b4a6dba5315d1a7c1')

pkgver() {
  # Grab version from package.json and append revisions since and last git commit_hash.
  cd "${_pkgname}"
  version=$(jq -r '.version' package.json 2>/dev/null | tr '-' '.')
  commit_hash=$(git rev-parse --short HEAD 2>/dev/null)
  latest_tag=$(git tag --sort=-v:refname | head -n1 2>/dev/null)
  commits_ahead=$( [[ -n "$latest_tag" ]] && git rev-list --count HEAD --not "$latest_tag" || echo 0 )
  [[ -n "$version" ]] && [[ -n "$commit_hash" ]] && echo "${version}.r${commits_ahead}.g${commit_hash}" || echo "unknown"
}

prepare() {
  cd "${_pkgname}"

  # git-lfs hook needs to be installed for one of the dependencies
  export GIT_CONFIG_GLOBAL="$HOME/.gitconfig"
  git lfs install

  # Allow higher Node versions
  sed -E 's/("node": ")([0-9])/\1>=\2/' -i package.json

  # Install dependencies for sticker-creator
  pnpm install --dir sticker-creator

  # Configure electron-builder's Linux target for the current Arch architecture.
  case "${CARCH}" in
    "aarch64") electron_arch="arm64" ;;
    *) electron_arch="x64" ;;
  esac
  node scripts/prepare_linux_build.mts deb "${electron_arch}"

  # Install dependencies for signal-desktop
  pnpm install --frozen-lockfile
}

build() {
  cd "${_pkgname}"

  # Build the sticker creator
  pnpm --prefix ./sticker-creator/ run build

  # Build signal-desktop
  pnpm run build
}

package() {
  cd "${_pkgname}"

  case "${CARCH}" in
    "aarch64") folder="linux-arm64-unpacked" ;;
    *) folder="linux-unpacked" ;;
  esac

  install -d "${pkgdir}/usr/lib"
  # fakeroot owns the tree, so file ownership need not be copied
  cp -a --no-preserve=ownership "release/${folder}" "${pkgdir}/usr/lib/${_pkgname,,}"

  # Launcher
  install -Dm755 "${srcdir}/${pkgname}.sh" "${pkgdir}/usr/bin/${_pkgname,,}"

  chmod u+s "${pkgdir}/usr/lib/${_pkgname,,}/chrome-sandbox"

  install -Dm 644 "../signal.desktop" -t "${pkgdir}/usr/share/applications"
  for i in 16 24 32 48 64 128 256 512 1024; do
    install -Dm 644 "build/icons/png/${i}x${i}.png" \
      "${pkgdir}/usr/share/icons/hicolor/${i}x${i}/apps/${_pkgname,,}.png"
  done

  # move the polkit actions into the correct place. See also
  # https://github.com/signalapp/Signal-Desktop/blob/v8.30.0/patches/app-builder-lib.patch#L155-L181
  install -d "${pkgdir}/usr/share/polkit-1/actions"
  for _policy in enable-backups view-aep plaintext-export; do
    mv "${pkgdir}/usr/lib/${_pkgname,,}/resources/org.signalapp.${_policy}.policy" \
      "${pkgdir}/usr/share/polkit-1/actions/org.signalapp.${_pkgname,,}.${_policy}.policy"
    chmod 644 "${pkgdir}/usr/share/polkit-1/actions/org.signalapp.${_pkgname,,}.${_policy}.policy"
  done
}
