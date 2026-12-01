# Maintainer: Renan BS <renan.biegel@gmail.com>
pkgname=orca-ade-bin
pkgver=1.4.285
pkgrel=3
pkgdesc='Next-gen IDE for parallel agentic development'
arch=('x86_64' 'aarch64')
url='https://orca.dev/'
license=('MIT')
depends=(
  # Electron runtime, as linked by /opt/Orca/orca-ide
  'alsa-lib' 'at-spi2-core' 'cairo' 'dbus' 'expat' 'gcc-libs' 'glib2'
  'glibc' 'gtk3' 'hicolor-icon-theme' 'libcups' 'libnotify' 'libsecret'
  'libx11' 'libxcb' 'libxcomposite' 'libxdamage' 'libxext' 'libxfixes'
  'libxkbcommon' 'libxrandr' 'libxss' 'libxtst' 'mesa' 'nspr' 'nss' 'pango'
  'systemd-libs' 'util-linux-libs' 'xdg-utils'
  # Mapped from the .deb's own Depends: python3-gi/gir1.2-atspi-2.0 drive GUI
  # automation for the agents, xclip/xdotool/xvfb are the X tooling it calls.
  'python' 'python-gobject' 'xclip' 'xdotool' 'xorg-server-xvfb'
)
optdepends=(
  'libappindicator-gtk3: system tray indicator'
  'vulkan-icd-loader: Vulkan backend for GPU-backed features'
)
makedepends=('libarchive')
checkdepends=('desktop-file-utils')
provides=("orca-ide=${pkgver}")
conflicts=('orca-ide' 'orca-ide-bin' 'onorca-bin' 'stably-orca' 'stably-orca-bin' 'stably-orca-git')
# Duplicates of the same prebuilt upstream release that are being merged into
# this one; pacman swaps them out when this package is installed.
replaces=('orca-ide' 'orca-ide-bin' 'onorca-bin')
options=('!strip' '!debug')

# Upstream ships a self-contained Electron runtime in /opt/Orca, so the package
# never depends on extra/electronNN and the prebuilt native modules (node-pty,
# @parcel/watcher) always match the ABI they were compiled against.
_upstream='https://github.com/stablyai/orca'
_debrel="${_upstream}/releases/download/v${pkgver}"
source=("LICENSE-${pkgver}::https://raw.githubusercontent.com/stablyai/orca/v${pkgver}/LICENSE")
source_x86_64=("${_debrel}/orca-ide_${pkgver}_amd64.deb")
source_aarch64=("${_debrel}/orca-ide_${pkgver}_arm64.deb")
sha512sums=('faaf3b47b8ad4018071f90277e350ec5a6f393f0b43cf7f8d8ce94ac5553a57c94476ed282491e6899da0543fcdecd08598931e3ef1bb06ca8aaa388da13e70f')
sha512sums_x86_64=('5cc6fda73f1a0b208d60cb624acb9092532a94cacc253c21788803e9e760a6df26b18c3a2d9dcfa6453c3148e3dbdba64c75ebc47da3c6daaa664fd52290c62b')
sha512sums_aarch64=('7a87ebbb0adee2ff62768cf8dd469c28c8445b2dac3a603c23228b51ee0e21d77c3ffe1e24417b71d2128df32367b38547e525f773770a6abf974d250306a66a')

# Files the package is built around. Anything here disappearing from the .deb
# means upstream changed its layout and the package needs a human look.
_payload=(
  'opt/Orca/orca-ide'
  'opt/Orca/libffmpeg.so'
  'opt/Orca/libvk_swiftshader.so'
  'opt/Orca/libvulkan.so.1'
  'opt/Orca/chrome-sandbox'
  'opt/Orca/resources/app.asar'
  'opt/Orca/resources/app.asar.unpacked/out/cli/index.js'
  'opt/Orca/resources/bin/orca-ide'
  'usr/share/applications/orca-ide.desktop'
)
# Everything below must run: the Electron runtime, the zygote helper and the
# CLI shim that /usr/bin/orca-ide points at.
_executables=(
  'opt/Orca/orca-ide'
  'opt/Orca/chrome-sandbox'
  'opt/Orca/resources/bin/orca-ide'
  'opt/Orca/resources/app.asar.unpacked/out/cli/index.js'
)
_icons=(16 24 32 48 64 128 256 512)

_debname() {
  case $CARCH in
    x86_64)  printf 'orca-ide_%s_amd64.deb\n' "$pkgver" ;;
    aarch64) printf 'orca-ide_%s_arm64.deb\n' "$pkgver" ;;
    *)       printf 'unsupported architecture: %s\n' "$CARCH" >&2; return 1 ;;
  esac
}

prepare() {
  # The .deb is an ar archive; unpack only the payload, not Debian metadata.
  bsdtar --no-same-owner -xf "$(_debname)" data.tar.xz
}

check() {
  local list entry mode line electron desktop

  # 1. Upstream layout. Fail loudly instead of shipping a half-broken app.
  list=$(bsdtar -tf data.tar.xz)
  for entry in "${_payload[@]}"; do
    grep -qxF -- "./${entry}" <<<"$list" || {
      printf 'error: %s is missing from the upstream payload\n' "$entry" >&2
      return 1
    }
  done
  for entry in "${_icons[@]}"; do
    grep -qxF -- "./usr/share/icons/hicolor/${entry}x${entry}/apps/orca-ide.png" <<<"$list" || {
      printf 'error: missing %sx%s hicolor icon\n' "$entry" "$entry" >&2
      return 1
    }
  done

  # 2. Executable bits, checked on the listing so package() stays a plain copy.
  while read -r mode line; do
    [[ ${mode:0:4} == '-rwx' ]] || {
      printf 'error: not executable in the payload: %s\n' "$line" >&2
      return 1
    }
  done < <(bsdtar -tvf data.tar.xz "${_executables[@]/#/.\/}")

  # 3. Desktop entry: absolute Exec into the bundled runtime, the icon name we
  # patch below, the WM class Electron sets, and the orca:// scheme handler.
  desktop=$(bsdtar -xOf data.tar.xz ./usr/share/applications/orca-ide.desktop)
  for entry in \
    'Exec=/opt/Orca/orca-ide %U' \
    'Icon=orca-ide' \
    'StartupWMClass=orca'
  do
    grep -qxF -- "$entry" <<<"$desktop" || {
      printf 'error: desktop entry lost "%s"\n' "$entry" >&2
      return 1
    }
  done
  grep -qE '^MimeType=.*x-scheme-handler/orca' <<<"$desktop" || {
    printf 'error: desktop entry no longer registers the orca:// scheme\n' >&2
    return 1
  }
  # The Chromium sandbox must stay enabled: no --no-sandbox anywhere.
  ! grep -qF -- '--no-sandbox' <<<"$desktop" || {
    printf 'error: desktop entry disables the Chromium sandbox\n' >&2
    return 1
  }
  printf '%s\n' "$desktop" >"$srcdir/orca-ide.desktop"
  local verdict
  verdict=$(desktop-file-validate "$srcdir/orca-ide.desktop" 2>&1) || {
    printf '%s\n' "$verdict" >&2
    printf 'error: desktop-file-validate rejected the entry\n' >&2
    return 1
  }

  # 4. Runtime identity, so a silent Electron bump shows up in the build log.
  # Read the whole stream: grep -m1 would exit early and bsdtar would die on a
  # broken pipe. All matches are then collapsed to the first one.
  electron=$(bsdtar -xOf data.tar.xz ./opt/Orca/orca-ide |
    grep -a -o 'Electron/[0-9][0-9.]*')
  electron=${electron%%$'\n'*}
  [[ -n $electron ]] || {
    printf 'error: cannot determine the bundled Electron version\n' >&2
    return 1
  }
  printf 'bundled runtime: %s\n' "$electron"
}

package() {
  bsdtar --no-same-owner -xf data.tar.xz -C "$pkgdir"

  # Debian postinst equivalent: the payload has no /usr/bin entry, only the
  # shim, which resolves the app relative to its own (symlink) path.
  install -dm755 "$pkgdir/usr/bin"
  ln -s /opt/Orca/resources/bin/orca-ide "$pkgdir/usr/bin/orca-ide"

  # Chromium's zygote needs the setuid helper on hosts without unprivileged
  # user namespaces; the .deb ships it as 0755.
  chmod 4755 "$pkgdir/opt/Orca/chrome-sandbox"

  # Icon name: Tela (GNOME screen reader) ships `orca`, and KDE drops the `-ide`
  # suffix, so `Icon=orca-ide` resolves to the accessibility glyph. An
  # underscore cannot collide with a theme icon name.
  local icon
  for icon in "$pkgdir"/usr/share/icons/hicolor/*/apps/orca-ide.png; do
    mv -- "$icon" "${icon%orca-ide.png}orca_ide.png"
  done
  sed -i 's/^Icon=orca-ide$/Icon=orca_ide/' \
    "$pkgdir/usr/share/applications/orca-ide.desktop"

  install -Dm644 "LICENSE-${pkgver}" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  # Debian changelog; upstream's release notes live on GitHub.
  rm -rf -- "$pkgdir/usr/share/doc"

  # 5. Final tree: assert what check() cannot see before package() runs.
  for icon in "${_icons[@]}"; do
    [[ -s $pkgdir/usr/share/icons/hicolor/${icon}x${icon}/apps/orca_ide.png ]] || {
      printf 'error: missing %sx%s icon after renaming\n' "$icon" "$icon" >&2
      return 1
    }
  done
  grep -qx 'Icon=orca_ide' "$pkgdir/usr/share/applications/orca-ide.desktop" || {
    printf 'error: desktop entry still points at the colliding icon name\n' >&2
    return 1
  }
  [[ $(stat -c '%a' "$pkgdir/opt/Orca/chrome-sandbox") == 4755 ]] || {
    printf 'error: chrome-sandbox is not setuid\n' >&2
    return 1
  }
  [[ -L $pkgdir/usr/bin/orca-ide && -x $pkgdir/opt/Orca/resources/bin/orca-ide ]] || {
    printf 'error: CLI shim or its symlink is broken\n' >&2
    return 1
  }
  [[ ! -e $pkgdir/usr/share/doc ]] || {
    printf 'error: /usr/share/doc was not pruned\n' >&2
    return 1
  }
}
