# Maintainer: Bernardo Pinto Gomes <bernardopgomes@hotmail.com>
pkgname=streamworks-bin
pkgver=1.21.0
pkgrel=1
pkgdesc='Streaming Hub local-first para desktop, web e operações'
arch=('x86_64')
url='https://github.com/bernardopg/streamworks'
license=('MIT')
depends=(
  'alsa-lib'
  'fuse2'
  'glibc'
  'gtk3'
  'hicolor-icon-theme'
  'mesa'
  'nss'
  'zlib'
)
optdepends=(
  'ffmpeg: transcode e compatibilidade de codecs'
  'mpv: reprodução externa e fallback de diagnóstico'
  'tor: validação de listas por proxy Tor'
)
provides=("streamworks=${pkgver}" "streamworks-hub=${pkgver}")
conflicts=('streamworks' 'streamworks-hub')
options=('!strip' '!debug')

_release_base='https://github.com/bernardopg/streamworks/releases'
# Every size below is declared in the hicolor index.theme. Shipping a single
# size leaves the launcher upscaling one bitmap; shipping a size outside the
# theme index makes the lookup fail and fall back to a generic icon.
_icon_sizes=(16 22 24 32 48 64 72 96 128 192 256 512)
validpgpkeys=('BAA02ADB0110F341143B612200142FAC7F3B52D9') # StreamWorks Release
source=(
  "streamworks-${pkgver}.AppImage::${_release_base}/download/v${pkgver}/StreamWorks-Hub-${pkgver}-${CARCH}.AppImage"
  "streamworks-${pkgver}.AppImage.asc::${_release_base}/download/v${pkgver}/StreamWorks-Hub-${pkgver}-${CARCH}.AppImage.asc"
  'streamworks.desktop'
  'LICENSE'
  'streamworks-16.png'
  'streamworks-22.png'
  'streamworks-24.png'
  'streamworks-32.png'
  'streamworks-48.png'
  'streamworks-64.png'
  'streamworks-72.png'
  'streamworks-96.png'
  'streamworks-128.png'
  'streamworks-192.png'
  'streamworks-256.png'
  'streamworks-512.png'
)
sha256sums=(
  '4b3d0a46ab28fb59703c5da943c3d16c5acf316234de6f2f32df328a29abccde'
  'SKIP'
  'acc50f91fb906893da66db639a7be7b6eb16869f4a72bedcff4be5c3f507dc15'
  'adb5560313a4503a634ac61dc73d397be6b3fa39603bc51ed0151dc36fdad943'
  'acbbc16cec389b5433140c058284ced9c4d4a2aff3685d36fc4549c376da17d9'
  '0e87a05a5f6c4dbf127ad026e3b01b9799f1fff3a0dac2099e46325ef71ce9b0'
  '9d0325af080af6f91046030a671244437b5a9726d2f5cfd12d454cb7f8c73274'
  '7eefc8daf7d5d09df606b2aa66033074f2a30b6408430601ecb9e9631a8b4936'
  '863feb7c91611cab41e121efe132a4b3661c2737a385aca8eaee11ef714f65d9'
  '9f0ca4bfd34f1d49033bcb1de76faabf1e291efb973eb89a94fb7fe1fa69ebbe'
  '02fa245b3ee41c873fe56df1839a82b2e4b73ae4d7b177fbbc9e188591070aec'
  '21fa9b6515a37864fec4247c20b398bce68bed518535f29788293fe73e862cfc'
  'f6a02f3113efe59bc9a49e761b9c229e22648068513ce83d507ae2722700d211'
  'e54a38278b265fac9b6cb99aab46b6b4ce8cfc1d0592ec146554d4a4312c31ca'
  'b180d5b91d628ee627b081bbe1d08aef578c34689fce0bb7eab376d449faa521'
  '52df7bf21686d888ef737256b345b3fbd89357a3322faf689e2b545a66c18214'
)

package() {
  install -Dm755 "${srcdir}/streamworks-${pkgver}.AppImage" \
    "${pkgdir}/usr/lib/streamworks/StreamWorks-Hub.AppImage"
  install -Dm644 "${srcdir}/streamworks.desktop" \
    "${pkgdir}/usr/share/applications/streamworks.desktop"
  local _size
  for _size in "${_icon_sizes[@]}"; do
    install -Dm644 "${srcdir}/streamworks-${_size}.png" \
      "${pkgdir}/usr/share/icons/hicolor/${_size}x${_size}/apps/streamworks.png"
  done
  install -Dm644 "${srcdir}/LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -d "${pkgdir}/usr/bin"
  ln -s /usr/lib/streamworks/StreamWorks-Hub.AppImage \
    "${pkgdir}/usr/bin/streamworks-hub"
  ln -s /usr/lib/streamworks/StreamWorks-Hub.AppImage \
    "${pkgdir}/usr/bin/streamworks"
}
