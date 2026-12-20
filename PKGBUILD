# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=ufo-filters
pkgver=0.17.0
pkgrel=1
pkgdesc='Image processing and reconstruction plugins for UFO'
arch=(x86_64)
url=https://github.com/ufo-kit/ufo-filters
license=(LGPL-3.0-or-later)
depends=(ufo-core glibc glib2 json-glib ocl-icd libtiff libjpeg-turbo hdf5 pango cairo libgomp zeromq libgcc libstdc++)
makedepends=(meson opencl-headers)
checkdepends=(python-h5py python-pyopencl python-gobject pocl python-numpy python-tifffile)
source=('ufo-filters-0.17.0.tar.gz::https://github.com/ufo-kit/ufo-filters/archive/refs/tags/v0.17.0.tar.gz')
sha256sums=(caf4c16a3870596604dfe226102c9727efaa60f74e010ba38ff55da6917409df)

prepare() {
  mv ufo-filters-0.17.0 source
  # Reduce the squared coordinate modulo two periods before conversion
  # to float. sinpi/cospi avoid rounding a large phase in radians.
  sed -i -e '/float x = (idx >=/,/float arg;/s/float \([xyz]\) =/long \1 =/' \
    -e 's/arg = -M_PI_F \* (/arg = -(/' \
    -e 's@x \* x / orig_width@(float) ((x * x) % (2L * orig_width)) / orig_width@g' \
    -e 's@y \* y / orig_height@(float) ((y * y) % (2L * orig_height)) / orig_height@g' \
    -e 's@z \* z / orig_depth@(float) ((z * z) % (2L * orig_depth)) / orig_depth@g' \
    -e 's/= cos (arg);/= cospi (arg);/; s/= sin (arg);/= sinpi (arg);/' source/src/kernels/fft.cl
  # The Chirp-z modulation only writes the input extent. Clear the padded
  # region before each transform, including reuse for the inverse transform.
  sed -i '/Multiply input with Chirp-z coefficients/i\    const cl_float zero = 0.0f;\n    const size_t bytes = 2 * sizeof (cl_float) * fft_work_size[0] * fft_work_size[1] * fft_work_size[2];\n    UFO_RESOURCES_CHECK_CLERR (clEnqueueFillBuffer (queue, tmp_mem, \&zero, sizeof zero, 0, bytes, 0, NULL, NULL));' source/src/common/ufo-fft.c
  # fft_pack uses the padded row and plane strides, but the destination only
  # contains the requested number of planes. Limit the OpenCL launch depth.
  sed -i '/ufo_profiler_call (profiler, queue, pack_kernel, fft_req.n_dims, fft_work_size, NULL);/c\    gsize pack_size[3] = { fft_work_size[0], fft_work_size[1], ft_work_size[2] };\n    ufo_profiler_call (profiler, queue, pack_kernel, fft_req.n_dims, pack_size, NULL);' source/src/common/ufo-fft.c
  sed -i 's/tifffile.imsave(/tifffile.imwrite(/g; s/\.tostring()/\.tobytes()/g' source/tests/{make-input*,check-*,*.sh,*.py}
}

build() {
  arch-meson source build
  meson compile -C build
}

check() {
  export PYTHONFAULTHANDLER=1 PYTHONUNBUFFERED=1
  export POCL_MAX_PTHREAD_COUNT=2 UFO_DEVICE_TYPE=cpu
  export UFO_KERNEL_PATH="$srcdir/source/src/kernels"
  meson test -C build --num-processes 1 --timeout-multiplier 5 --print-errorlogs
}

package() {
  meson install -C build --destdir "$pkgdir"
}
