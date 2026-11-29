#!/bin/bash

set -e -o pipefail

SYMLINK_PATH=/opt/microchip/mplabx/java

if [[ ! -e "${SYMLINK_PATH}/bin/java" ]]; then
  if java_home=$(archlinux-java-run --min 8 --max 8 --java-home --feature javafx); then
    ln -sf "${java_home}" "${SYMLINK_PATH}"
    echo "MPLABX IDE java runtime set to ${java_home}"
  else
    echo "No compatible java 8 runtime found for MPLABX IDE"
    echo "Install the recommended runtime (jdk8-zulu-fx-bin) or another jdk 8 with OpenJFX support"
    exit 1
  fi
fi
