# ffmpeg-cuda-full

This Arch Linux package builds FFmpeg from a signed release tag. It provides the shared FFmpeg libraries, the Chromium compatibility symbol, `ffmpeg`, `ffplay`, `ffprobe` and `qt-faststart`. It conflicts with the stock `ffmpeg` package. The nonfree build is for local use and cannot be redistributed.

## Features

- NVIDIA CUDA filters, NVENC, NVDEC and CUVID, plus VAAPI, VDPAU, Vulkan and OpenCL
- H.264 through x264 and OpenH264, HEVC through x265 and Kvazaar, plus AV1 and VP9
- Fraunhofer FDK AAC, Shine and LAME MP3, TwoLAME MP2 and Game Music Emu input
- DVD-Video demuxing, teletext decoding, Tesseract OCR, frei0r effects and libcaca video output

## Build and runtime requirements

The build targets the host CPU and uses makepkg's `MAKEFLAGS` for parallelism. The build needs `cuda` and the `glslc` compiler from `shaderc`. Running NVIDIA acceleration requires a supported GPU and driver.

The build queries `nvidia-smi` and selects the highest portable PTX target supported by `nvcc` that works on every detected GPU. For example, an RTX 3090 Ti uses `compute_86` when available. If GPU detection is unavailable or incomplete, as in some chroots, the build uses the lowest portable toolkit target. If a detected GPU predates every available target, the build stops with an error.

The package requires `tesseract-data-eng` for FFmpeg’s default OCR language, so pacman selects English automatically. Additional language packs are optional. The frei0r and AviSynth integrations need `frei0r-plugins` and `avisynthplus` respectively at runtime.

Before compilation, the recipe checks for CUDA and Vulkan scaling, DVD and game music input, libcaca output, OCR and frei0r. The package checks verify the three program versions, shared library SONAMEs, Chromium symbol and selected codecs and filters. They do not run a hardware encode.

## Install

### With paru

```bash
paru --combinedupgrade -S ffmpeg-cuda-full
```

### Manual build

```bash
git clone https://aur.archlinux.org/ffmpeg-cuda-full.git
cd ffmpeg-cuda-full
makepkg -si
```

Confirm pacman's prompt to remove the conflicting stock `ffmpeg` package.

The package installs `ffmpeg`, `ffprobe`, `ffplay` and `qt-faststart` in `/usr/bin`. On Arch, `/usr/sbin` links to `/usr/bin`. If `which` lists `/usr/sbin/ffmpeg`, both paths reach the same executable. Use `pacman -Qo "$(command -v ffmpeg)"` to check its owner and installed package revision.

When Arch rebuilds packages for a new FFmpeg ABI, upgrade this package and its repository consumers in one transaction.

```bash
paru --combinedupgrade -Syu ffmpeg-cuda-full
```

For a manual atomic upgrade, build against the current repository state in a clean chroot with `devtools`, then expose that archive through a temporary local repository so pacman can resolve it together with the repository packages.

```bash
pkgctl build --clean
tmp_dir=$(mktemp -d)
chmod 0755 "$tmp_dir"
cp ./ffmpeg-cuda-full-*.pkg.tar.zst "$tmp_dir/"
repo-add "$tmp_dir/ffmpeg-cuda-full-local.db.tar.zst" \
  "$tmp_dir"/ffmpeg-cuda-full-*.pkg.tar.zst
cp /etc/pacman.conf "$tmp_dir/pacman.conf"
printf '\n[ffmpeg-cuda-full-local]\nSigLevel = Optional TrustAll\nServer = file://%s\n' \
  "$tmp_dir" >> "$tmp_dir/pacman.conf"
sudo pacman --config "$tmp_dir/pacman.conf" -Syu ffmpeg-cuda-full
```
