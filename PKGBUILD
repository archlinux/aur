# Maintainer: Jay Man <jhollis.ga@gmail.com>

pkgname=ffmpeg-cuda-full
pkgver=9.1
pkgrel=4
epoch=2
pkgdesc='FFmpeg with CUDA/NVENC, DVD demuxing, OCR and nonfree libfdk-aac'
arch=('x86_64')
url='https://ffmpeg.org/'
license=('GPL-3.0-only' 'LicenseRef-FFmpeg-nonfree')
depends=(
    'alsa-lib'
    'aom'
    'aribb24'
    'bzip2'
    'cairo'
    'dav1d'
    'fontconfig'
    'freetype2'
    'fribidi'
    'glib2'
    'glibc'
    'gmp'
    'gnutls'
    'gsm'
    'harfbuzz'
    'jack'
    'kvazaar'
    'lame'
    'lcms2'
    'libass'
    'libavc1394'
    'libbluray'
    'libbs2b'
    'libcaca'
    'libcdio-paranoia'
    'libdrm'
    'libdvdnav'
    'libdvdread'
    'libfdk-aac'
    'libgcc'
    'libgme'
    'libiec61883'
    'libjxl'
    'libmodplug'
    'libmysofa'
    'libopenmpt'
    'libplacebo'
    'libpulse'
    'libraw1394'
    'librist'
    'librsvg'
    'libsoxr'
    'libssh'
    'libtheora'
    'libva'
    'libvdpau'
    'libvorbis'
    'libvpx'
    'libwebp'
    'libx11'
    'libxcb'
    'libxext'
    'libxml2'
    'libxv'
    'lilv'
    'nvidia-utils'
    'ocl-icd'
    'onevpl'
    'opencore-amr'
    'openh264'
    'openjpeg2'
    'opus'
    'rav1e'
    'rubberband'
    'sdl2'
    'shine'
    'smbclient'
    'snappy'
    'sndio'
    'speex'
    'srt'
    'svt-av1'
    'tesseract'
    'tesseract-data-eng'
    'twolame'
    'v4l-utils'
    'vapoursynth'
    'vid.stab'
    'vmaf'
    'vulkan-icd-loader'
    'x264'
    'x265'
    'xvidcore'
    'xz'
    'zeromq'
    'zimg'
    'zlib'
    'zvbi'
)
makedepends=(
    'amf-headers'
    'avisynthplus'
    'clang'
    'cuda'
    'ffnvcodec-headers'
    'frei0r-plugins'
    'git'
    'ladspa'
    'mesa'
    'nasm'
    'opencl-headers'
    'perl'
    'python'
    'shaderc'
    'spirv-headers'
    'vulkan-headers'
)
optdepends=(
    'avisynthplus: AviSynth script input'
    'frei0r-plugins: Frei0r video effects support'
    'intel-media-driver: VAAPI driver for Intel Broadwell and newer GPUs'
    'intel-media-sdk: Intel QuickSync support (legacy)'
    'ladspa: LADSPA filters'
    'libva-utils: VAAPI diagnostics including vainfo'
    'mesa: VAAPI driver for AMD/older Intel GPUs'
    'onevpl-intel-gpu: Intel QuickSync support'
)
provides=(
    "ffmpeg=${epoch}:${pkgver}"
    'libavcodec.so'
    'libavdevice.so'
    'libavfilter.so'
    'libavformat.so'
    'libavutil.so'
    'libswresample.so'
    'libswscale.so'
)
conflicts=('ffmpeg')
install=ffmpeg-cuda-full.install
options=('!lto')
source=(
    "git+https://git.ffmpeg.org/ffmpeg.git?signed#tag=n${pkgver}"
    "0001-Add-av_stream_get_first_dts-for-Chromium.patch"
    "0002-vulkan-portability.patch"
)
b2sums=('e1aaa1362a3c5bdc4db84bae74d5df76c30f78cfe2be44bd210f0891deb5816a25be1fe9b2a945dfa46b7776d943a544930b3831fd2bc3505d8f69673ecd5349'
        'e5f7b79f7731be9ee5a7280a9221fb531ac5a2d9820fc5870b68b0eabea667dfbe8f39f41c1e1763a4c84982896afaa54c81ff57847d203b70afafd726689e5d'
        '94067e6af0d1cdfa76c8a75ddd906e536a10df8a7b4f98c7d926952d27b94668875ee1d25abbf5d868eb0bd26d154a743560014604cf65b4f3b019366102fc40')
validpgpkeys=('DD1EC9E8DE085C629B3E1846B18E8928B3948D64') # Michael Niedermayer <michael@niedermayer.cc>

prepare() {
    cd ffmpeg || return 1

    # Restore av_stream_get_first_dts for Chromium-derived consumers
    # (qt6-webengine, electron, chromium). https://crbug.com/1251779
    git apply -3 ../0001-Add-av_stream_get_first_dts-for-Chromium.patch
    git apply ../0002-vulkan-portability.patch
}

build() {
    cd ffmpeg || return 1

    local _targets _arch _target _feature _gpus _cap _gpu _lowest

    # Replace whole architecture tokens so x86-64-v3 cannot become native-v3.
    CFLAGS=$(sed -E 's/-march=[^[:space:]]+/-march=native/; s/-mtune=[^[:space:]]+/-mtune=native/' <<<"$CFLAGS")
    CFLAGS="${CFLAGS/-O2/-O3}"
    CXXFLAGS=$(sed -E 's/-march=[^[:space:]]+/-march=native/; s/-mtune=[^[:space:]]+/-mtune=native/' <<<"$CXXFLAGS")
    CXXFLAGS="${CXXFLAGS/-O2/-O3}"

    # FFmpeg's configure expects threads="yes"/"no" internally.
    # makepkg can leak threads=<N> from MAKEFLAGS which breaks dependency checks.
    unset threads THREADS

    PATH="/opt/cuda/bin:/usr/bin/core_perl:$PATH"
    export PATH

    # FFmpeg emits one PTX target, so it must run on the oldest visible GPU.
    if _gpus=$(nvidia-smi --query-gpu=compute_cap --format=csv,noheader,nounits 2>/dev/null); then
        while read -r _cap; do
            if [[ ! $_cap =~ ^([1-9][0-9]*)\.([0-9])$ ]]; then
                _lowest=
                break
            fi
            _gpu=${BASH_REMATCH[1]}${BASH_REMATCH[2]}
            if [[ -z ${_lowest:-} ]] || (( _gpu < _lowest )); then
                _lowest=$_gpu
            fi
        done <<< "$_gpus"
    fi

    # A newer GPU can use older PTX. Without a reliable GPU list, keep
    # the toolkit's lowest portable target for builds in clean chroots.
    _targets=$(nvcc --list-gpu-arch) || return 1
    while read -r _arch; do
        [[ $_arch =~ ^compute_([1-9][0-9]*)$ ]] || continue
        _arch=${BASH_REMATCH[1]}
        if [[ -n ${_lowest:-} ]]; then
            (( _arch <= _lowest && _arch > ${_target:-0} )) || continue
        elif [[ -n ${_target:-} ]] && (( _arch >= _target )); then
            continue
        fi
        _target=$_arch
    done <<< "$_targets"
    if [[ -z ${_target:-} ]]; then
        echo "nvcc has no compatible PTX target${_lowest:+ for compute_$_lowest}. Check nvcc --list-gpu-arch." >&2
        return 1
    fi
    printf 'CUDA PTX target: compute_%s (lowest detected GPU: %s)\n' "$_target" "${_lowest:-unavailable}"

    ./configure \
        --prefix=/usr \
        --cpu=host \
        --disable-debug \
        --disable-static \
        --disable-stripping \
        --enable-alsa \
        --enable-amf \
        --enable-avisynth \
        --enable-bzlib \
        --enable-cuda \
        --enable-cuda-llvm \
        --enable-cuda-nvcc \
        --enable-cuvid \
        --enable-ffmpeg \
        --enable-ffnvcodec \
        --enable-ffplay \
        --enable-ffprobe \
        --enable-frei0r \
        --enable-gmp \
        --enable-gnutls \
        --enable-gpl \
        --enable-iconv \
        --enable-ladspa \
        --enable-lcms2 \
        --enable-libaom \
        --enable-libaribb24 \
        --enable-libass \
        --enable-libbluray \
        --enable-libbs2b \
        --enable-libcaca \
        --enable-libcdio \
        --enable-libdav1d \
        --enable-libdrm \
        --enable-libdvdnav \
        --enable-libdvdread \
        --enable-libfdk-aac \
        --enable-libfontconfig \
        --enable-libfreetype \
        --enable-libfribidi \
        --enable-libgme \
        --enable-libgsm \
        --enable-libharfbuzz \
        --enable-libiec61883 \
        --enable-libjack \
        --enable-libjxl \
        --enable-libkvazaar \
        --enable-libmodplug \
        --enable-libmp3lame \
        --enable-libmysofa \
        --enable-libopencore-amrnb \
        --enable-libopencore-amrwb \
        --enable-libopenh264 \
        --enable-libopenjpeg \
        --enable-libopenmpt \
        --enable-libopus \
        --enable-libplacebo \
        --enable-libpulse \
        --enable-librav1e \
        --enable-librist \
        --enable-librsvg \
        --enable-librubberband \
        --enable-libshine \
        --enable-libsmbclient \
        --enable-libsnappy \
        --enable-libsoxr \
        --enable-libspeex \
        --enable-libsrt \
        --enable-libssh \
        --enable-libsvtav1 \
        --enable-libtesseract \
        --enable-libtheora \
        --enable-libtwolame \
        --enable-libv4l2 \
        --enable-libvidstab \
        --enable-libvmaf \
        --enable-libvorbis \
        --enable-libvpl \
        --enable-libvpx \
        --enable-libwebp \
        --enable-libx264 \
        --enable-libx265 \
        --enable-libxcb \
        --enable-libxcb-shape \
        --enable-libxcb-shm \
        --enable-libxcb-xfixes \
        --enable-libxml2 \
        --enable-libxvid \
        --enable-libzimg \
        --enable-libzmq \
        --enable-libzvbi \
        --enable-lv2 \
        --enable-lzma \
        --enable-nonfree \
        --enable-nvdec \
        --enable-nvenc \
        --enable-opencl \
        --enable-pic \
        --enable-pthreads \
        --enable-sdl2 \
        --enable-shared \
        --enable-sndio \
        --enable-vaapi \
        --enable-vapoursynth \
        --enable-vdpau \
        --enable-version3 \
        --enable-vulkan \
        --enable-xlib \
        --enable-zlib \
        --glslc=/usr/bin/glslc \
        --nvccflags="-gencode arch=compute_${_target},code=compute_${_target} -O2" \
        --extra-cflags="-I/opt/cuda/include" \
        --extra-ldflags="-L/opt/cuda/lib64"

    # A successful configure can still omit filters when a tool probe fails.
    for _feature in SCALE_VULKAN_FILTER SCALE_CUDA_FILTER DVDVIDEO_DEMUXER LIBGME_DEMUXER CACA_OUTDEV OCR_FILTER FREI0R_FILTER; do
        if ! grep -Fxq "CONFIG_${_feature}=yes" ffbuild/config.mak; then
            echo "Missing $_feature. Check $PWD/ffbuild/config.log for failed probes." >&2
            return 1
        fi
    done

    make
    make tools/qt-faststart
    make doc/ff{mpeg,play,probe}.1
}

check() {
    cd ffmpeg || return 1

    local _component _program _version _encoders _filters LD_LIBRARY_PATH
    for _component in avcodec avdevice avfilter avformat avutil swresample swscale; do
        readelf -d "lib${_component}/lib${_component}.so" | grep -F '(SONAME)' >/dev/null
    done
    nm -D libavformat/libavformat.so | grep -E '[[:space:]]av_stream_get_first_dts(@@[^[:space:]]+)?$' >/dev/null

    LD_LIBRARY_PATH=$(printf '%s:' "$PWD"/lib{avcodec,avdevice,avfilter,avformat,avutil,swresample,swscale})
    LD_LIBRARY_PATH=${LD_LIBRARY_PATH%:}
    export LD_LIBRARY_PATH
    for _program in ffmpeg ffprobe ffplay; do
        _version=$("./$_program" -hide_banner -version)
        if [[ $_version != "$_program version n$pkgver "* ]]; then
            echo "Unexpected $_program version: ${_version%%$'\n'*}" >&2
            return 1
        fi
    done

    ./ffmpeg -hide_banner -hwaccels | grep -Fx cuda >/dev/null
    _encoders=$(./ffmpeg -hide_banner -encoders)
    for _component in av1_nvenc h264_nvenc hevc_nvenc libfdk_aac libopenh264 libshine libtwolame; do
        grep -Eq "^[[:space:]]*[VA][^[:space:]]*[[:space:]]+${_component}[[:space:]]" <<< "$_encoders" || {
            echo "Missing encoder $_component" >&2
            return 1
        }
    done
    ./ffmpeg -hide_banner -decoders | grep -E '[[:space:]]libzvbi_teletextdec[[:space:]]' >/dev/null || {
        echo "Missing teletext decoder libzvbi_teletextdec" >&2
        return 1
    }
    _filters=$(./ffmpeg -hide_banner -filters)
    for _component in lv2 scale_cuda scale_vulkan frei0r ocr; do
        grep -Eq "^[[:space:]]+[.A-Z|]+[[:space:]]+${_component}[[:space:]]" <<< "$_filters" || {
            echo "Missing filter $_component" >&2
            return 1
        }
    done
}

package() {
    cd ffmpeg || return 1
    make DESTDIR="${pkgdir}" install
    install -Dm755 tools/qt-faststart "${pkgdir}/usr/bin/qt-faststart"
    install -Dm644 LICENSE.md "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.md"
}
