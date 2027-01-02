# Maintainer: Ismet Togay <ismet.togay at gmail dot com>
# Contributor: Fahim Montasir Misbah <fahim@scirex.me>

pkgname=command-code-desktop
pkgver=0.2.9
pkgrel=1
_electron=electron43
pkgdesc="Desktop app for Command Code, an AI coding agent that learns your coding taste"
arch=('x86_64')
url="https://commandcode.ai/desktop"
# Proprietary, covered by https://commandcode.ai/terms. The Apache-2.0 label in
# upstream's package metadata comes with no license text or published source
license=('LicenseRef-command-code')
depends=(
  "$_electron"
  'glibc'
  'hicolor-icon-theme'
  'libgcc'
  'libnotify' # loaded at runtime
  'libsecret' # loaded at runtime
  'libstdc++'
  'xdg-utils'
)
makedepends=('desktop-file-utils')
optdepends=(
  'git: repository status, diffs, commits and worktrees'
  'github-cli: GitHub repositories and pull requests'
  'nodejs: design skill checks and npx-based MCP servers'
  'org.freedesktop.secrets: encrypted credential storage'
  'ripgrep: fast and complete code search'
)
conflicts=('commandcode-bin')
replaces=('commandcode-bin') # renamed to command-code-desktop
options=('!strip' '!debug' '!emptydirs') # prebuilt binaries
source=("$pkgname-$pkgver.deb::https://github.com/CommandCodeAI/desktop/releases/download/v$pkgver/CommandCode-$pkgver-amd64.deb"
        'LICENSE-command-code')
sha256sums=('06629a90452a8868a71245f3112bfb91bcc3f18c3f3d62850372dbf1b4d19003'
            '8f08bdf5aa3989801a83a5d3ce95264c63935a1d91bb1bd632fd3b25bfae6fd8')

prepare() {
  rm -rf deb
  mkdir deb
  bsdtar -xf data.tar.xz -C deb
  cd deb

  # The app must run on the Electron major version it was built for
  local bundled
  bundled=$(grep -aoE 'Electron/[0-9]+' 'opt/Command Code/command-code' | sort -u)
  if [[ $bundled != "Electron/${_electron#electron}" ]]; then
    echo "Upstream ships '$bundled', but this package uses $_electron" >&2
    return 1
  fi

  cd 'opt/Command Code/resources'

  # The tray icons sit in Electron's own resources directory upstream;
  # look for them inside the app instead
  sed -i 's|join(process\.resourcesPath, "tray")|join(here, "../../resources/tray")|' \
    app/out/main/index.js
  grep -qF 'app.isPackaged ? join(here, "../../resources/tray")' app/out/main/index.js

  # Arch's Electron launcher exports these two for the app itself. Keep them from
  # the agent engine, or Electron projects it runs would believe they are packaged
  local filter='([name]) => !/^ELECTRON_(FORCE_IS_PACKAGED|IS_DEV)$/.test(name)'
  sed -i "/utilityProcess\.fork(ENGINE_ENTRY,/,/});/ \
    s#\.\.\.process\.env,#...Object.fromEntries(Object.entries(process.env).filter($filter)),#" \
    app/out/main/index.js
  grep -qF "$filter" app/out/main/index.js

  # The helper that reaps leftover child processes runs a script with Electron's
  # binary, which treats it as an app to open unless told to act as Node.js
  sed -i 's|(process\.execPath, \["-e", script\], {|&\n      env: { ...process.env, ELECTRON_RUN_AS_NODE: "1" },|' \
    app/node_modules/@commandcode/harness/dist/index.js
  grep -qF 'ELECTRON_RUN_AS_NODE: "1"' app/node_modules/@commandcode/harness/dist/index.js

  # Settings > Updates: point to the AUR instead of offering upstream's download
  local note='Updates in the app are turned off. '
  note+="Update the $pkgname package from the AUR instead."
  sed -i -E "s#\"Installed from a Linux package[^\"]*(\"\),tone:\"quiet\",action:)[[:alnum:]_\$]+#\"$note\1null#" \
    app/out/renderer/assets/index-*.js
  grep -qF "$note\"),tone:\"quiet\",action:null" app/out/renderer/assets/index-*.js

  # Native modules for other platforms
  find app/node_modules/@{crosscopy,lydell} -mindepth 1 -maxdepth 1 \
    \( -name 'clipboard-*' -o -name 'node-pty-*' \) ! -name '*-linux-x64*' -exec rm -r {} +

  # Development files
  find app/node_modules -type f \
    \( -name '*.map' -o -name '*.d.ts' -o -name '*.d.[cm]ts' \) -delete

  desktop-file-edit \
    --set-key=Exec --set-value="$pkgname %U" \
    --set-comment='AI coding agent that learns your coding taste' \
    "$srcdir/deb/usr/share/applications/command-code.desktop"
}

package() {
  # Upstream's updater is off unless APPIMAGE is set, which the app would inherit
  # when started from another program's AppImage
  install -Dm755 /dev/stdin "$pkgdir/usr/bin/$pkgname" <<EOF
#!/bin/sh
unset APPIMAGE
exec $_electron /usr/lib/$pkgname "\$@"
EOF
  install -Dm644 LICENSE-command-code -t "$pkgdir/usr/share/licenses/$pkgname/"

  cd deb
  install -d "$pkgdir/usr/lib/$pkgname/resources"
  cp -R --preserve=mode,timestamps 'opt/Command Code/resources/app/.' "$pkgdir/usr/lib/$pkgname/"
  cp -R --preserve=mode,timestamps 'opt/Command Code/resources/tray' \
    "$pkgdir/usr/lib/$pkgname/resources/"
  cp -R --preserve=mode,timestamps usr/share/{applications,icons} "$pkgdir/usr/share/"
}
