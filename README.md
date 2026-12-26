# Deshader build and package scripts
These scripts will download the last development version of Deshader, build it and create a package for macOS, Arch Linux or Debian-based systems. These scripts also include a [Desktop file](deshader.desktop), icons, and header files for using [Zig and C API](https://github.com/OSDVF/deshader/blob/main/guide/API.md).

## Arch Linux
To create Arch package, run 
```bash
makepkg
```

To install the package, run
```bash
sudo pacman -U deshader*
```

## Debian and Ubuntu
If you're on a Debian-based system, install [Pacstall](https://pacstall.dev/q/install) and run
```bash
bash pacstall.bash
```
The script generates `deshader-git.pacscript` from `PKGBUILD` and builds the package with Pacstall (downloading Zig 0.17.1 if it is not already installed). Run `bash generate-pacscript.bash` to generate the pacscript without building. To install the package, run
```bash
sudo apt install ./deshader-git-*.deb
```

### Ubuntu package CI
The GitHub workflow builds packages for Ubuntu 22.04, 24.04, and 26.04 using Pacstall in `.github/workflows/packages.yml`. The Pacstall recipe also supports newer releases such as Ubuntu 26.10.

## macOS
To create macOS package, run
```bash
bash makeapp.bash
```
It will create `Deshader.app`. To install it, drag and drop it to the Applications folder.

## Prebuilt packages
Packages for macOS, several Linux distributions and Windows are available on [Deshader releases page](https://github.com/osdvf/deshader/releases).

## License
These build scripts are public domain. Deshader (including the icons) is licensed under the GPLv3-Derived Copyleft + NO CLAUDE License (GPLNC-1.0).
