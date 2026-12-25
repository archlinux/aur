# Maintainer: RedbeanW <redbeana44945 at gmail dot com>
# Contributor: Filipe Laíns (FFY00) <lains@archlinux.org>
# Contributor: Bert Peters <bertptrs@archlinux.org>
# Contributor: Quentin Michaud <mh4ckt3mh4ckt1c4s@archlinux.org>
# Contributor: Michael Hansen <zrax0111 gmail com>
# Contributor: Francisco Magalhães <franmagneto gmail com>

pkgname=code-oss
pkgdesc='The Open Source build of Visual Studio Code (vscode) editor'
# Important: Remember to check https://github.com/microsoft/vscode/wiki/How-to-Contribute#prerequisites for target node version
_electron=electron43
pkgver=1.151.1
pkgrel=3
arch=('x86_64')
url='https://github.com/microsoft/vscode'
license=('MIT')
depends=(
  $_electron
  'hicolor-icon-theme'
  'libsecret'
  'libx11'
  'libxkbfile'
  'ripgrep')
optdepends=(
  'bash-completion: Bash completions'
  'zsh: Zsh completions'
  'git: built-in Git integration'
  'krb5: Kerberos proxy authentication'
  'bubblewrap: agent terminal sandboxing'
  'socat: agent terminal sandboxing')
makedepends=(
  'desktop-file-utils'
  'git'
  'jq'
  'krb5'
  'node-gyp'
  'nodejs-lts-krypton>=24.22.3'
  'pnpm>=12.26.0'
  'python')
provides=("code=$pkgver" "vscode=$pkgver")
conflicts=('code')
options=('!strip' '!debug')
source=(vscode::"git+https://github.com/microsoft/vscode.git#tag=$pkgver"
        'code.mjs'
        'code.sh'
        'product_json.diff'
        'clipath.patch'
        'remove-copilot.patch'
        'remove-foundry-local.patch'
        'remove-msal-broker.patch'
        'remove-vsce-sign.patch'
        # REMOVE IT once Arch updates electron43 to >= 43.8.13.
        'fix-webgl-terminal-font.patch'
        # Originally taken from https://github.com/termux/termux-packages/raw/0974620c52e72d0c80bcc8a42bad482555f629e8/x11-packages/code-oss/0009-openvsx-extension-signature.patch
        '0009-openvsx-extension-signature.patch')
sha512sums=('67107e353c1344394790d8b26f38148af089b5deaaf75de0f9d5208cc3ed1b243c62a6e892c17859280ac53c29456db7cd4ee08ed4c071027ca5d7639ad402de'
            '793f9ff6306e3992ac89802d98110cba288ea1181a901467333293b7d76182ef9792c2a39ff49d9347a18a174b1f42bc58862091dff583f4146c2704eea28033'
            '937299c6cb6be2f8d25f7dbc95cf77423875c5f8353b8bd6cd7cc8e5603cbf8405b14dbf8bd615db2e3b36ed680fc8e1909410815f7f8587b7267a699e00ab37'
            'b1aa0d7c5b3e3e8ba1172822d75ea38e90efc431b270e0b4ca9e45bf9c0be0f60922c8618969ef071b5b6dbd9ac9f030294f1bf49bcc28c187b46d113dca63a7'
            'e570b30cd470190aa56596913478d5fb8ba265a0f8c9d1408ea2118612cc69a360cc55e4523c3dc9c65f73e3dea53fc6620c97f6592fb9f86c3aca51ad3d9744'
            '9d00c5f6bdb13d1193407a2095b5bd02487e97866d732967bc2451dc75354cbe3020d9104c91ef8ae0d54eb872c2632bf3daee4c519f75ccc710b2a71011badf'
            '70bdbdf9c3754178a68fa2315a8c676aab65301210a55477e76497009b4702fcfd7a8765b7d26700f814b9f02fc64bbfbd1c8653149b418f133bbc37cf33298c'
            '5996d5ce43c2b7a1ac16fd97e4eb69cc13b0ec08134f21bb18b38e472c1d76e37125a198947cd40c896ecbd69580070d60a998769c801df06100a1332629fe7d'
            '91aecc4eb0b32892a70e19dc8216bb810133f5730191e48f19fc03398d9efd464b5664f883fdf58df81264a8852ad35fb1a287578c36c5ef08c1685664835a95'
            '3439530090f5b59b56793d0d7c2f039e51f5b9a0df6ff67b4862f9dac68136338f3ca2a38485720e9736019f80f58a0f38b7def8f80a656358b83b1ede7ef2b5'
            'bfd1a1feb9e6250e086c5a8513f325a2623e6724c094f2125f0c6fb36b88d8416745bd5f5e21a7f6e82bc45104d8ea0050210a7ba46befcb99f39052bf7ece13')

# Even though we don't officially support other archs, let's
# allow the user to use this PKGBUILD to compile the package
# for their architecture
case "$CARCH" in
  i686)
    _vscode_arch=ia32
    _electron_arch=ia32
    ;;
  x86_64)
    _vscode_arch=x64
    _electron_arch=x64
    ;;
  armv7h)
    _vscode_arch=arm
    _electron_arch=armv7l
    ;;
  aarch64)
    _vscode_arch=arm64
    _electron_arch=arm64
    ;;
  riscv64)
    _vscode_arch=riscv64
    _electron_arch=riscv64
    ;;
  *)
    # Needed for mksrcinfo
    _vscode_arch=DUMMY
    _electron_arch=DUMMY
    ;;
esac

prepare() {
  cd vscode

  local _electronver
  _electronver=$(jq -er '.nativeBuild.target | split(".")[0]' package.json)
  if [[ "electron$_electronver" != "$_electron" ]]; then
    echo "Wrong electron dependency. Change _electron to electron$_electronver"
    exit 1
  fi

  # Change electron binary name to the target electron
  sed -e "s|name=electron|name=$_electron |" \
      -e '/PKGBUILD/d' \
      -i "$srcdir/code.sh"
  sed "1s|.*|#!/usr/lib/$_electron/electron|" -i "$srcdir/code.mjs"

  # Exclude macOS terminal scripts and native prebuilds from the Linux bundle.
  sed -i '/externalTerminal.*\.scpt/d' build/next/resources.ts
  printf '\n**/prebuilds/darwin-*/**\n' >> build/.moduleignore.linux

  patch -p1 -i "$srcdir/remove-copilot.patch"
  # Keep the shared service interfaces and errors, but drop the implementations
  # that load the Copilot API and the SDK's native model bridge.
  # WARNING: On each upgrade, review both files below. Each sed command deletes
  # from the matched class declaration to EOF, including any new code after it.
  local _agent=src/vs/platform/agentHost/node
  sed -i '/^export class CopilotApiService extends /,$d' "$_agent/shared/copilotApiService.ts"
  sed -i '/^export class LocalModelSetupService extends /,$d' "$_agent/copilot/localModelBridge/localModelSetupService.ts"

  # Keep browser-based MSAL sign-in and discard any native broker files from a previous build.
  patch -p1 -i "$srcdir/remove-msal-broker.patch"
  rm -f extensions/microsoft-authentication/dist/{libmsalruntime.so,msal-node-runtime.node}

  # On-device dictation requires the Foundry Local native runtime published only to Microsoft's CDN.
  patch -p1 -i "$srcdir/remove-foundry-local.patch"

  # The desktop build doesn't ship the Claude or Codex CLIs (loaded at runtime via product.agentSdks).
  sed -i '/"@anthropic-ai\/claude-agent-sdk":/d; /"@openai\/codex":/d' package.json

  # see https://gitlab.archlinux.org/archlinux/packaging/packages/code/-/issues/42
  sed -r "s/\bsourcemap:\s*[\"'](inline|linked)[\"']/sourcemap: false/" -i \
    build/next/*.ts
  # Exclude dependency sourcemaps before gulp packs them into node_modules.asar.
  printf '\n**/*.map\n' >> build/.moduleignore.linux

  # This patch no longer contains proprietary modifications.
  # See https://github.com/Microsoft/vscode/issues/31168 for details.
  patch -p0 -i "$srcdir/product_json.diff"

  # OpenVSX signature verification
  patch -p1 -i "$srcdir/remove-vsce-sign.patch"
  patch -p1 -i "$srcdir/0009-openvsx-extension-signature.patch"
  jq '.dependencies["node-ovsx-sign"] = "~1.2.0"' package.json > package.json.tmp
  mv package.json.tmp package.json

  # The compile cache is specific to the bundled Electron and requires launching it.
  sed -i '/if (shouldGenerateNodeCompileCache(/,/^\s*}/d' build/gulpfile.vscode.ts

  # Set the commit and build date
  local _commit _date
  _commit=$(git rev-parse HEAD)
  _date=$(date -u -Is --date=@"$SOURCE_DATE_EPOCH" | sed 's/\+00:00/Z/')
  sed -e "s/@COMMIT@/$_commit/" -e "s/@DATE@/$_date/" -i product.json

  # Patch appdata and desktop file
  sed -i 's|/usr/share/@@NAME@@/@@NAME@@|@@NAME@@|g
          s|@@NAME_SHORT@@|Code|g
          s|@@NAME_LONG@@|Code - OSS|g
          s|@@NAME@@|code-oss|g
          s|@@ICON@@|com.visualstudio.code.oss|g
          s|@@EXEC@@|code-oss|g
          s|@@LICENSE@@|MIT|g
          s|@@URLPROTOCOL@@|vscode|g' \
          resources/linux/code{.appdata.xml,.desktop,-url-handler.desktop}

  desktop-file-edit --set-key StartupWMClass --set-value code-oss resources/linux/code.desktop

  cp resources/linux/{code,code-oss}-url-handler.desktop
  desktop-file-edit --set-key MimeType --set-value x-scheme-handler/code-oss resources/linux/code-oss-url-handler.desktop

  # Add completions for code-oss
  cp resources/completions/bash/code resources/completions/bash/code-oss
  cp resources/completions/zsh/_code resources/completions/zsh/_code-oss

  # Patch completions with correct names
  sed -i 's|@@APPNAME@@|code|g' resources/completions/{bash/code,zsh/_code}
  sed -i 's|@@APPNAME@@|code-oss|g' resources/completions/{bash/code-oss,zsh/_code-oss}

  patch -p1 -i "$srcdir/clipath.patch"

  # REMOVE IT once Arch updates electron43 to >= 43.8.13.
  patch -p1 -i "$srcdir/fix-webgl-terminal-font.patch"
}

build() {
  cd vscode
  export ELECTRON_SKIP_BINARY_DOWNLOAD=1 PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD=1
  export npm_config_node_gyp=/usr/lib/node_modules/node-gyp/bin/node-gyp.js
  export pnpm_config_frozen_lockfile=false
  export pnpm_config_pm_on_fail=ignore
  export XDG_CACHE_HOME="$srcdir"
  pnpm install --cpu="$_vscode_arch"
  # Drop the embedded macOS applet ZIP before sudo-prompt is packed into the ASAR.
  grep -q '^var APPLET = ' node_modules/@vscode/sudo-prompt/index.js
  sed -i "s/^var APPLET = .*/var APPLET = '';/" node_modules/@vscode/sudo-prompt/index.js
  pnpm run gulp vscode-linux-${_vscode_arch}-min
}

package() {
  # Keep the application path used by code.sh and the desktop icon.
  local _appdir="$pkgdir/usr/lib/code"

  # Install resource files
  install -dm 755 "$_appdir"
  cp -r --no-preserve=ownership --preserve=mode VSCode-linux-$_vscode_arch/resources/app/* "$_appdir/"
  # Clean up sourcemaps, duplicate node-gyp intermediates, and Windows-only native binaries
  echo "Removed $(find "$_appdir" -name '*.map' -print -delete | wc -l) sourcemaps"
  find "$_appdir" -name obj.target -type d -prune -exec rm -rf {} +
  find "$_appdir" -name '*.win32-*.node' -delete
  chmod -R u=rwX,go=rX "$pkgdir"

  # Replace included ripgrep with system copy
  # The package includes quite a few so just detect and replace
  find "$pkgdir" -name rg -print0 | xargs -0 -I {} ln -vsf /usr/bin/rg {}

  # Install binary
  install -Dm 755 code.sh "$pkgdir"/usr/bin/code-oss
  install -Dm 755 code.mjs "$_appdir/code.mjs"
  ln -sf code-oss "$pkgdir"/usr/bin/code

  # Install appdata and desktop file
  install -Dm 644 vscode/resources/linux/code.appdata.xml "$pkgdir"/usr/share/metainfo/code-oss.appdata.xml
  install -Dm 644 vscode/resources/linux/code.desktop "$pkgdir"/usr/share/applications/code-oss.desktop
  install -Dm 644 vscode/resources/linux/code-url-handler.desktop "$pkgdir"/usr/share/applications/code-url-handler.desktop
  install -Dm 644 vscode/resources/linux/code-oss-url-handler.desktop "$pkgdir"/usr/share/applications/code-oss-url-handler.desktop
  install -Dm 644 VSCode-linux-$_vscode_arch/resources/app/resources/linux/code.png "$pkgdir"/usr/share/pixmaps/com.visualstudio.code.oss.png
  mkdir --parents --verbose "$pkgdir"/usr/share/icons/hicolor/scalable/apps
  ln --symbolic --force /usr/lib/code/out/media/code-icon.svg "$pkgdir"/usr/share/icons/hicolor/scalable/apps/com.visualstudio.code.oss.svg

  # Install bash and zsh completions
  install -Dm 644 vscode/resources/completions/bash/code "$pkgdir"/usr/share/bash-completion/completions/code
  install -Dm 644 vscode/resources/completions/bash/code-oss "$pkgdir"/usr/share/bash-completion/completions/code-oss
  install -Dm 644 vscode/resources/completions/zsh/_code "$pkgdir"/usr/share/zsh/site-functions/_code
  install -Dm 644 vscode/resources/completions/zsh/_code-oss "$pkgdir"/usr/share/zsh/site-functions/_code-oss

  # Install license files
  install -Dm 644 VSCode-linux-$_vscode_arch/resources/app/LICENSE.txt "$pkgdir"/usr/share/licenses/$pkgname/LICENSE
  install -Dm 644 VSCode-linux-$_vscode_arch/resources/app/ThirdPartyNotices.txt "$pkgdir"/usr/share/licenses/$pkgname/ThirdPartyNotices.txt
}
