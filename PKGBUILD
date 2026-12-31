# Maintainer: txtsd <aur.archlinux@ihavea.quest>
# Maintainer: Donald Webster <fryfrog@gmail.com>

pkgname=recyclarr
_pkgname=Recyclarr
pkgver=9.3.0
pkgrel=2
pkgdesc='Automatically synchronize recommended settings from the TRaSH guides to your Sonarr/Radarr instances.'
arch=(x86_64 aarch64 armv7h)
url='https://recyclarr.dev'
license=('MIT')
depends=(
  aspnet-runtime-11.0
  git
  glibc # ld-linux-x86-64.so.2, libc.so.6, libdl.so.2, libm.so.6, libpthread.so.0
  sqlite
)
makedepends=(
  bun
  aspnet-targeting-pack-11.0
  dotnet-sdk-11.0
)
optdepends=(
  'sonarr: Smart PVR for newsgroup and torrent users.'
  'radarr: Movie organizer/manager for usenet and torrent users.'
)
backup=('etc/recyclarr/recyclarr.yml')
source=(
  "git+https://github.com/recyclarr/recyclarr.git#tag=v${pkgver}"
  recyclarr.service
  recyclarr.sysusers
  recyclarr.timer
  recyclarr.tmpfiles
  recyclarr.yml
)
sha256sums=('cd1b92aff53d69d82c4538ad976bc557ec90a390c4010a0c526835dd94c78e73'
            '208eb341bb383fdf8418dd0ee8b334712d1fd5139b6d8e2ec38e4417a6f30e2c'
            '7822b03a6394ab7ebaf964d6e72c582aae4084a5d0a57186f622777df4bfb933'
            'e8a2959e079a6a77c3eefaf77defd69e76944c2a1378257dcaf0286abde002a6'
            '5b662aeeee6dc04e4604fc5e4c5c7dfc48d97487ce4eb4c2f02da618c1f95ace'
            '8ce9c98d785980e930d39ab9bc24131736c42b6cc69eb2217810fd0652f2c0e6')

case ${CARCH} in
  x86_64) _CARCH='x64' ;;
  aarch64) _CARCH='arm64' ;;
  armv7h) _CARCH='arm' ;;
esac

_framework='net11.0'
_runtime="linux-${_CARCH}"
_artifacts="src/bin/Release/${_framework}/publish"

prepare() {
  cd "${pkgname}"

  # Prepare frontend
  pushd web
  bun install --frozen-lockfile
  popd

  # Prepare backend
  for project in src/Recyclarr.Cli src/Recyclarr.Server; do
    dotnet restore "${project}" \
      -p:NuGetAudit=false \
      --runtime "${_runtime}" \
      --locked-mode
  done

}

build() {
  cd "${pkgname}"

  # Build frontend
  pushd web
  bun run build
  popd

  # Build backend
  export DOTNET_CLI_TELEMETRY_OPTOUT=1
  export DOTNET_NOLOGO=1
  export DOTNET_SKIP_FIRST_TIME_EXPERIENCE=1
  for project in src/Recyclarr.Cli src/Recyclarr.Server; do
    dotnet publish "${project}" \
      --output ${_artifacts} \
      --framework ${_framework} \
      --no-self-contained \
      --no-restore \
      --configuration Release \
      --runtime ${_runtime} \
      -p:AssemblyVersion=${pkgver} \
      -p:AssemblyConfiguration=master \
      && dotnet build-server shutdown # Build servers do not terminate automatically
  done
}

package() {
  cd "${pkgname}"
  install -dm755 "${pkgdir}/usr/lib/recyclarr"

  cp -dr "${_artifacts}/"* "${pkgdir}/usr/lib/recyclarr"

  # License
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

  cd "${srcdir}"
  install -Dm644 recyclarr.yml "${pkgdir}/etc/recyclarr/recyclarr.yml"
  install -Dm644 recyclarr.service "${pkgdir}/usr/lib/systemd/system/recyclarr.service"
  install -Dm644 recyclarr.timer "${pkgdir}/usr/lib/systemd/system/recyclarr.timer"
  install -Dm644 recyclarr.sysusers "${pkgdir}/usr/lib/sysusers.d/recyclarr.conf"
  install -Dm644 recyclarr.tmpfiles "${pkgdir}/usr/lib/tmpfiles.d/recyclarr.conf"
}
