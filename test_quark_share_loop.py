#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""离线自检：只测纯函数与状态文件，不发任何网络请求。"""
import os
import tempfile
import unittest
from pathlib import Path

import quark_share_loop as q


class TestParseShareUrl(unittest.TestCase):
    def test_basic(self):
        pwd, code, fid = q.parse_share_url("https://pan.quark.cn/s/abc123XYZ")
        self.assertEqual(pwd, "abc123XYZ")
        self.assertEqual(code, "")
        self.assertEqual(fid, "0")

    def test_passcode_in_query(self):
        pwd, code, fid = q.parse_share_url("https://pan.quark.cn/s/abc123XYZ?pwd=4321#/list/share")
        self.assertEqual(pwd, "abc123XYZ")
        self.assertEqual(code, "4321")
        self.assertEqual(fid, "0")

    def test_explicit_passcode_wins(self):
        _, code, _ = q.parse_share_url("https://pan.quark.cn/s/abc123XYZ?pwd=4321", "9999")
        self.assertEqual(code, "9999")

    def test_fragment_subfolder_fid(self):
        fid32 = "0e577e68a9b4447eb95c05a1cf90cabc"
        _, _, fid = q.parse_share_url(
            f"https://pan.quark.cn/s/abc123XYZ#/list/share/{fid32}-%E8%B5%84%E6%96%99"
        )
        self.assertEqual(fid, fid32)

    def test_bad_url(self):
        with self.assertRaises(q.QuarkError):
            q.parse_share_url("https://example.com/not-a-share")


class TestSafeComponent(unittest.TestCase):
    def test_illegal_chars(self):
        self.assertEqual(q.safe_component('a/b\\c:d*e?"f<g>h|i'), "a_b_c_d_e_f_g_h_i")

    def test_empty_and_dots(self):
        self.assertEqual(q.safe_component("  ...  ", "fallback"), "fallback")
        self.assertEqual(q.safe_component("  正常  名称  "), "正常 名称")


class TestAuthAndFatalDetection(unittest.TestCase):
    def test_auth_codes(self):
        self.assertTrue(q.is_auth_payload({"code": 31001, "message": "请重新登录"}))
        self.assertTrue(q.is_auth_payload({"code": "NO_AUTH"}))
        self.assertTrue(q.is_auth_payload({"code": 0, "message": "not login"}))
        self.assertFalse(q.is_auth_payload({"code": 0, "message": "ok"}))

    def test_fatal_share_codes(self):
        self.assertIsNotNone(q.fatal_message({"code": 24001, "message": "该分享已失效"}))
        self.assertIsNotNone(q.fatal_message({"code": 41008, "message": "需要提取码"}))
        self.assertIsNone(q.fatal_message({"code": 0, "message": "ok"}))


class TestParseDownloadsJson(unittest.TestCase):
    def test_list_shape(self):
        tasks, keys = q.parse_downloads_json(
            '[{"fid":"f1","status":"done"},{"fid":"f2","status":"downloading"}]'
        )
        self.assertEqual(len(tasks), 2)
        self.assertEqual(keys, ["f1", "f2"])

    def test_wrapped_shape(self):
        tasks, _ = q.parse_downloads_json('{"code":0,"data":{"tasks":[{"fid":"f1","state":"done"}]}}')
        self.assertEqual(tasks[0]["fid"], "f1")

    def test_invalid(self):
        self.assertEqual(q.parse_downloads_json("not json")[0], [])


class TestSyncState(unittest.TestCase):
    def test_roundtrip(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "state.json"
            s = q.SyncState.load(str(p))
            self.assertFalse(s.is_done("pwd", "/"))
            s.mark("pwd", "/", {"entries": 3})
            self.assertTrue(s.is_done("pwd", "/"))
            s2 = q.SyncState.load(str(p))
            self.assertTrue(s2.is_done("pwd", "/"))
            self.assertEqual(s2.done[s2.key("pwd", "/")]["entries"], 3)


class TestGoQuarkConfigParams(unittest.TestCase):
    def test_common_params_from_device(self):
        cfg = q.GoQuarkConfig(
            path=Path("/x"), raw={},
            device={
                "platform": "darwin", "device_name": "MacBook Pro chen",
                "login_ut": "UTXXXX", "wsguid": "GUIDXXXX",
            },
            cookies={"__uid": "u", "__pus": "p"},
            goquark_bin="/usr/bin/goquark", download_dir="/data/Download",
        )
        p = cfg.common_params("drive-pc.quark.cn")
        self.assertEqual(p["pr"], "ucpro")
        self.assertEqual(p["fr"], "pc")
        self.assertEqual(p["mi"], "MacBook Pro chen")
        self.assertEqual(p["ut"], "UTXXXX")
        self.assertEqual(p["guid"], "GUIDXXXX")
        self.assertEqual(p["ve"], q.CLIENT_VERSION)
        self.assertIn("__uid=u", cfg.cookie_header)


if __name__ == "__main__":
    unittest.main(verbosity=2)
