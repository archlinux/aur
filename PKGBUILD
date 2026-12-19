# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=9remote
pkgver=3.0.60
pkgrel=1
_datachannel=0.32.3
pkgdesc="Control this machine's terminals, files, desktop and coding agents from a phone or browser"
arch=('x86_64' 'aarch64')
url="https://github.com/decolua/9remote"
license=('Apache-2.0')
depends=('glibc' 'libgcc' 'libstdc++' 'libx11' 'libxcb' 'libxtst' 'nodejs' 'wayland')
makedepends=('npm' 'patchelf')
options=('!strip' '!debug')
install="${pkgname}.install"
source=("https://registry.npmjs.org/${pkgname}/-/${pkgname}-${pkgver}.tgz")
noextract=("${pkgname}-${pkgver}.tgz")
_dcurl="https://github.com/murat-dogan/node-datachannel/releases/download/v${_datachannel}"
source_x86_64=("${_dcurl}/node-datachannel-v${_datachannel}-napi-v8-linux-x64.tar.gz")
source_aarch64=("${_dcurl}/node-datachannel-v${_datachannel}-napi-v8-linux-arm64.tar.gz")
sha256sums=('b23475151e2e5154f6f61eefc6f1bbac472b213f18d36d295378180e5b1eb253')
sha256sums_x86_64=('4092afc9cd594a3326eb1bd823da452b227b742ea8222689b2cea6f7344cf67a')
sha256sums_aarch64=('4bdbd80aeb11fb0a903318defe663a833a1f0af2615450fe10dab75c81723445')

build() {
  # The install scripts would write to the home directory and download binaries, so they stay off.
  npm install --global --prefix "${srcdir}/root" --cache "${srcdir}/npm-cache" \
    --ignore-scripts --omit=dev --no-audit --no-fund "${srcdir}/${pkgname}-${pkgver}.tgz"

  cd "${srcdir}/root/lib/node_modules/${pkgname}"
  # pacman updates this package: answer the built-in update check with the installed version.
  local f
  for f in dist/cli.cjs dist/server.cjs; do
    sed -i 's#process\.env\.NREMOTE_REGISTRY||`[^`]*`#`data:application/json,{"version":"'"${pkgver}"'"}`#' "$f"
    grep -qF 'data:application/json,{"version"' "$f"
  done

  [[ $(node -p 'require("./node_modules/node-datachannel/package.json").version') == "${_datachannel}" ]]
  cp -r "${srcdir}/build" node_modules/node-datachannel/

  # Keep only the prebuilt modules for this architecture and glibc.
  local cpu=x64
  [[ $CARCH == aarch64 ]] && cpu=arm64
  find node_modules -path '*/prebuilds/*' -mindepth 3 -type d \
    ! -name "linux-${cpu}" ! -name "*-linux-${cpu}" ! -name '@*' -prune -exec rm -r {} +
  find node_modules/koffi/build/koffi -mindepth 1 -maxdepth 1 ! -name "linux_${cpu}" -exec rm -r {} +
  find node_modules -path '*/prebuilds/*' -name '*.musl.node' -delete

  # An empty RUNPATH makes the loader search the current directory.
  patchelf --remove-rpath "node_modules/@julusian/jpeg-turbo/prebuilds/jpeg-turbo-linux-${cpu}/libturbojpeg.so.0"
}

package() {
  install -d "${pkgdir}/usr/lib/node_modules" "${pkgdir}/usr/bin"
  cp -r --no-preserve=ownership "${srcdir}/root/lib/node_modules/${pkgname}" "${pkgdir}/usr/lib/node_modules/"
  ln -s "../lib/node_modules/${pkgname}/dist/cli.cjs" "${pkgdir}/usr/bin/${pkgname}"
  chmod 755 "${pkgdir}/usr/lib/node_modules/${pkgname}/dist/cli.cjs"
  chmod -R u=rwX,go=rX "${pkgdir}/usr/lib/node_modules"
}
