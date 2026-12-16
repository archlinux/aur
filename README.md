# Building Flectar Mail on Arch Linux

For a low-memory machine, install [flectar-mail-bin](https://aur.archlinux.org/packages/flectar-mail-bin).
It packages the official release AppImage. Packaging version 0.1.0-beta.1
succeeded in a 512 MiB container with swap disabled. This measurement
covers packaging only. It does not measure memory use while reading mail.

Use `flectar-mail-git` to build the latest development sources. The PKGBUILD
limits parallel jobs based on RAM and cgroup v2 limits. Below 20 GiB it uses
one job and reduces optimization for the application crate. To request a
single job on a larger builder, run `makepkg -si CARGO_BUILD_JOBS=1`.

In a test of b309318, rebuilding the app with cached dependencies passed
the PDF checks in a 16 GiB container without swap. Peak memory for one
rustc process was 11.6 GiB. A clean build of 5cae394 hit the memory limit
while compiling dependencies at 1500 MiB without swap, even with one job,
LTO disabled and optimization level zero. If a source build gets SIGKILL,
check memory pressure and available swap before retrying.
