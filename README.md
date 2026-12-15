# Unstable Arch Linux package for gendex
> [!CAUTION]
> This package installs the latest commit (in-development version) of gendex.
> 
> To install the latest stable release, use [this package instead](https://git.staropensource.de/Packaging/gendex-arch).

This repository contains the `PKGBUILD` file required for building the latest
commit of [gendex](https://git.staropensource.de/StarOpenSource/gendex) for Arch Linux.

You can find this package on the AUR [here](https://aur.archlinux.org/packages/gendex-git).

# Index
- [How to build and install](#how-to-build-and-install)
- [Issue handling](#issue-handling)
- [Branches](#branches)
- [File paths](#file-paths)

# How to build and install
[Read this Arch Linux Wiki article.](https://wiki.archlinux.org/title/Arch_User_Repository)

# Issue handling
Please only submit issues if they aren't bug reports about the package or help requests.
Please keep them on the AUR only. This prevents unnecessary signups.

# Branches
This repository (at least if you view it on [sos!git](https://git.staropensource.de/Packaging/gendex-unstable-arch))
has two branches: `master` and `develop`. The `master` branch is the stable branch, where stable changes
are introduced. The `develop` branch is (as you might have already guessed) the development branch.

Please only submit PRs to the `develop` branch. Pull requests to the `master` branch will be rejected.

# File paths
This package installs the following file paths onto your system:

```plain
/usr/bin/gendex                               The gendex executable
/usr/share/gendex/templates                   Bundled templates, located at 'dist/templates' within gendex' repository
/usr/share/licenses/gendex/LICENSE            gendex's LICENSE file
/usr/share/licenses/gendex/TEMPLATE_LICENSES  File containing all the licenses of all the bundled templates
```
