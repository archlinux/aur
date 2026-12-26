# Maintainer: Nicola Hinssen <nicola.hinssen@gmail.com>
# Contributor: Bjorn Nostvold <bjorn.nostvold@gmail.com>
# Contributor: Maxime Gauduin <alucryd@archlinux.org>
# Contributor: Daniel Seymour <dannyseeless@gmail.com>

pkgname=emby-server-beta
pkgver=4.11.0.28
pkgrel=2
pkgdesc='Bring together your videos, music, photos, and live television'
arch=('x86_64')
url='https://emby.media'
license=('LicenseRef-Emby' 'GPL-3.0-or-later')
depends=('aspnet-runtime-8.0' 'bash' 'dotnet-runtime-8.0' 'fontconfig' 'glibc'
         'libdrm' 'libgcc' 'libstdc++' 'libva' 'libvips' 'libvpl' 'ocl-icd'
         'skia-sharp2' 'sqlite' 'vulkan-icd-loader' 'zlib')
optdepends=('vpl-gpu-rt: Intel Quick Sync on recent Intel GPUs'
            'intel-media-sdk: Intel Quick Sync on older Intel GPUs'
            'intel-media-driver: Intel VA-API support'
            'intel-compute-runtime: Intel OpenCL support'
            'nvidia-utils: NVIDIA NVDEC/NVENC support')
provides=('emby-server')
conflicts=('emby-server')
options=('!strip' '!debug')
backup=('etc/conf.d/emby-server')
install=emby-server.install

_zip="embyserver-netcore_${pkgver}.zip"
source=("https://github.com/MediaBrowser/Emby.Releases/releases/download/${pkgver}/${_zip}"
        'emby-server'
        'emby-server.conf'
        'emby-server.service'
        'license.docx')
noextract=("$_zip" 'license.docx')
sha256sums=('9418f2af50b9209ece81bbc85cd46c1dec58d906eb3d1e09165dd4f9d926f928'
            '6b13236873274459e9ee3a75c2346423d2581d58d084c42d08b683fb0570f1bf'
            'd8279df81cd13cadf28b7ee97497967af459be54413f99abfd2b8c0cd43a4cda'
            'a7f2e38d2d196984d1c1632c851215aea9072b3af998d10a6b68477ad886ea14'
            'a6d7ea65dcb06392479a85e1a10a7aeb872d803da6f784f6935fcd4ee63008c6')

prepare() {
  local native=system/runtimes/linux-x64/native

  # Use one release for the server and its media tools. Keep Arch's GPU
  # drivers and C++ runtime, and preserve Emby's $ORIGIN/../lib layout.
  rm -rf system native media
  mkdir -p native media/{bin,lib}
  bsdtar -xf "$_zip" --exclude 'system/runtimes' --exclude 'system/electron' --exclude 'system/EmbyServer' system
  bsdtar -xf "$_zip" -C native --strip-components 4 \
    "$native"/{ffmpeg,ffprobe,ffdetect} \
    "$native"/lib{avcodec,avdevice,avfilter,avformat,avutil,swresample,swscale}'.so.*'
  install -m755 -t media/bin native/{ffmpeg,ffprobe,ffdetect}
  install -m644 -t media/lib native/*.so.*
}

check() {
  local tool banner version='' codec
  test -s system/EmbyServer.dll
  for tool in ffmpeg ffprobe ffdetect; do
    banner=$(media/bin/"$tool" -version) || return 1
    banner=${banner%%$'\n'*}
    printf '%s\n' "$banner"
    if [[ ! $banner =~ ^$tool' version '([^[:space:]]+-emby_[^[:space:]]+) ]] ||
       [[ -n $version && $version != "${BASH_REMATCH[1]}" ]]; then
      printf 'Expected matching Emby builds of ffmpeg, ffprobe and ffdetect.\n' >&2
      return 1
    fi
    version=${BASH_REMATCH[1]}
    grep -Fxq "${tool^^}=/usr/lib/emby-server/bin/$tool" emby-server.conf
  done

  # Exercise encoding and probing without requiring a GPU.
  media/bin/ffmpeg -v error -f lavfi -i color=size=64x64 -frames:v 1 \
    -c:v libx264 -threads 1 -y test.mkv
  codec=$(media/bin/ffprobe -v error -select_streams v:0 -show_entries stream=codec_name \
    -of default=nw=1:nk=1 test.mkv)
  [[ $codec == h264 ]]
}

package() {
  local tool
  install -d "$pkgdir/usr/lib" "$pkgdir/opt/emby-server/bin"
  cp -a --no-preserve=ownership system "$pkgdir/usr/lib/emby-server"
  cp -a --no-preserve=ownership media/{bin,lib} "$pkgdir/usr/lib/emby-server/"

  # Retain the former paths for users with a customized /etc/conf.d/emby-server.
  for tool in ffmpeg ffprobe ffdetect; do
    ln -s "/usr/lib/emby-server/bin/$tool" "$pkgdir/opt/emby-server/bin/$tool"
  done

  install -Dm755 emby-server -t "$pkgdir/usr/bin/"
  install -Dm644 emby-server.service -t "$pkgdir/usr/lib/systemd/system/"
  install -Dm644 emby-server.conf "$pkgdir/etc/conf.d/emby-server"
  install -Dm644 license.docx -t "$pkgdir/usr/share/licenses/$pkgname/"
}
