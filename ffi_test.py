#!/usr/bin/env python3

"""Resolve the ICD and both compiler entry points even on builders
without a GPU.
"""

from ctypes import CDLL

icd = CDLL("./driver/libigdrcl_legacy1.so")
icd.clIcdGetPlatformIDsKHR
icd.legacy1_InitializeGmm
CDLL("./driver/libigdfcl.so.1").CIFCreateMain
CDLL("./driver/libigc.so.1").CIFCreateMain
