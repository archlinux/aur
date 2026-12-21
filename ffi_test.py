#!/usr/bin/env python3

"""Resolve both drivers and compiler entry points without a GPU."""

from ctypes import CDLL
from pathlib import Path

lib = Path("driver")
private = lib / "intel-compute-runtime-legacy1"

level_zero = CDLL(lib / "libze_intel_gpu_legacy1.so.1")
level_zero.zeGetGlobalProcAddrTable
level_zero.legacy1_InitializeGmm

icd = CDLL(private / "libigdrcl_legacy1.so")
icd.clIcdGetPlatformIDsKHR
icd.legacy1_InitializeGmm
CDLL(private / "libigdfcl.so.1").CIFCreateMain
CDLL(private / "libigc.so.1").CIFCreateMain
