#!/usr/bin/env python3
"""Unit tests for skills/explanatory-diagrams/scripts/drawio_tool.py."""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
TOOL = REPO / "skills/explanatory-diagrams/scripts/drawio_tool.py"
sys.path.insert(0, str(TOOL.parent))
import drawio_tool  # noqa: E402


class DrawioToolTests(unittest.TestCase):
    def _wrap_svg(self, mxfile_xml: str, svg_style: str = "background: #ffffff; background-color: #ffffff; color-scheme: light;", extra_svg: str = "") -> str:
        import html
        escaped = html.escape(mxfile_xml, quote=True)
        return (
            f'<?xml version="1.0" encoding="UTF-8"?>\n'
            f'<svg xmlns="http://www.w3.org/2000/svg" style="{svg_style}" width="1000px" height="600px" viewBox="0 0 1000 600" content="{escaped}">'
            f'<rect fill="#ffffff" width="100%" height="100%" x="0" y="0"/>'
            f"{extra_svg}</svg>"
        )

    def test_valid_diagram_passes_cleanly(self) -> None:
        xml = """<mxfile host="Electron">
  <diagram id="d1" name="Test">
    <mxGraphModel background="#ffffff">
      <root>
        <mxCell id="0"/>
        <mxCell id="1" parent="0"/>
        <mxCell id="b1" value="注文 API" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#f5f6f7;strokeColor=#64717d;fontSize=16;fontColor=#263238;fontStyle=1;" vertex="1" parent="1">
          <mxGeometry x="80" y="120" width="160" height="56" as="geometry"/>
        </mxCell>
        <mxCell id="b2" value="注文 DB" style="rounded=1;whiteSpace=wrap;html=1;fillColor=#eff4ff;strokeColor=#2154ce;fontSize=16;fontColor=#2154ce;fontStyle=1;" vertex="1" parent="1">
          <mxGeometry x="380" y="120" width="160" height="56" as="geometry"/>
        </mxCell>
        <mxCell id="e1" value="" style="endArrow=classic;html=1;strokeColor=#2154ce;strokeWidth=2;" edge="1" parent="1" source="b1" target="b2">
          <mxGeometry relative="1" as="geometry"/>
        </mxCell>
      </root>
    </mxGraphModel>
  </diagram>
</mxfile>"""
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "ok.drawio.svg"
            p.write_text(self._wrap_svg(xml), encoding="utf-8")
            res = drawio_tool.check_diagram(p)
            self.assertEqual(res["errors"], [])
            self.assertEqual(res["warnings"], [])

    def test_catches_export_contrast_and_uri_errors(self) -> None:
        xml = """<mxfile host="Electron">
  <diagram id="d1" name="Bad">
    <mxGraphModel>
      <root>
        <mxCell id="0"/>
        <mxCell id="1" parent="0"/>
        <mxCell id="img1" value="" style="shape=image;html=1;image=data:image/png;base64,AAAA;" vertex="1" parent="1">
          <mxGeometry x="40" y="40" width="100" height="100" as="geometry"/>
        </mxCell>
        <mxCell id="txt_orange" value="Authorized&lt;Order&gt;" style="text;html=1;fontColor=#e86b10;fontSize=15;" vertex="1" parent="1">
          <mxGeometry x="200" y="40" width="200" height="30" as="geometry"/>
        </mxCell>
      </root>
    </mxGraphModel>
  </diagram>
</mxfile>"""
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "bad.drawio.svg"
            p.write_text(self._wrap_svg(xml, svg_style=""), encoding="utf-8")
            res = drawio_tool.check_diagram(p)
            codes = {e["code"] for e in res["errors"]}
            self.assertIn("missing_light_theme", codes)
            self.assertIn("missing_svg_white_bg", codes)
            self.assertIn("missing_white_background", codes)
            self.assertIn("invalid_image_data_uri", codes)
            self.assertIn("unescaped_html_tag", codes)
            self.assertIn("palette_text_low_contrast", codes)

    def test_catches_text_overlap_and_container_center_collision(self) -> None:
        xml = """<mxfile host="Electron">
  <diagram id="d1" name="Overlap">
    <mxGraphModel background="#ffffff">
      <root>
        <mxCell id="0"/>
        <mxCell id="1" parent="0"/>
        <mxCell id="t1" value="画像の登録も配信も API 経由" style="text;html=1;align=left;fontSize=16;fontColor=#263238;" vertex="1" parent="1">
          <mxGeometry x="100" y="80" width="260" height="28" as="geometry"/>
        </mxCell>
        <mxCell id="t2" value="商品一覧にも毎回原本を配信" style="text;html=1;align=left;fontSize=16;fontColor=#64717d;" vertex="1" parent="1">
          <mxGeometry x="100" y="82" width="260" height="28" as="geometry"/>
        </mxCell>
        <mxCell id="box_outer" value="shipOrder.test.ts" style="rounded=1;html=1;fillColor=#f5f6f7;strokeColor=#64717d;fontSize=16;fontColor=#263238;" vertex="1" parent="1">
          <mxGeometry x="100" y="200" width="220" height="80" as="geometry"/>
        </mxCell>
        <mxCell id="pill_inner" value="vi.mock × 3" style="rounded=1;html=1;fillColor=#fff5e8;strokeColor=#e86b10;fontSize=14;fontColor=#263238;" vertex="1" parent="1">
          <mxGeometry x="130" y="226" width="160" height="28" as="geometry"/>
        </mxCell>
      </root>
    </mxGraphModel>
  </diagram>
</mxfile>"""
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "overlap.drawio.svg"
            p.write_text(self._wrap_svg(xml), encoding="utf-8")
            res = drawio_tool.check_diagram(p)
            codes = {e["code"] for e in res["errors"]}
            self.assertIn("text_overlap", codes)
            self.assertIn("container_center_collision", codes)

    def test_external_icon_label_does_not_false_positive_contrast(self) -> None:
        xml = """<mxfile host="Electron">
  <diagram id="d1" name="Icon">
    <mxGraphModel background="#ffffff">
      <root>
        <mxCell id="0"/>
        <mxCell id="1" parent="0"/>
        <mxCell id="u1" value="管理画面" style="shape=mxgraph.aws4.user;fillColor=#263238;fontColor=#263238;verticalLabelPosition=bottom;verticalAlign=top;align=center;html=1;fontSize=15;" vertex="1" parent="1">
          <mxGeometry x="100" y="100" width="48" height="48" as="geometry"/>
        </mxCell>
      </root>
    </mxGraphModel>
  </diagram>
</mxfile>"""
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "icon.drawio.svg"
            p.write_text(self._wrap_svg(xml), encoding="utf-8")
            res = drawio_tool.check_diagram(p)
            self.assertEqual(res["errors"], [])

    def test_png_crop_info_and_inject_images(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            td_p = Path(td)
            # Create a 40x20 test PNG via pure stdlib encoder
            rows = [bytearray([0x21, 0x54, 0xCE, 255] * 40) for _ in range(20)]
            src_png = td_p / "src.png"
            src_png.write_bytes(drawio_tool._encode_png_rgba(40, 20, rows))

            # Crop to 20x10 and downscale to width 10 (-> 10x5)
            cropped_png = td_p / "cropped.png"
            cw, ch = drawio_tool.crop_and_scale_png(src_png, cropped_png, rect=(5, 5, 20, 10), scale_max_width=10)
            self.assertEqual((cw, ch), (10, 5))

            # Verify pixel color via CLI image-info
            out = subprocess.check_output(
                [sys.executable, str(TOOL), "image-info", str(cropped_png), "--sample", "2,2"],
                text=True,
            )
            info = json.loads(out)
            self.assertEqual(info["width"], 10)
            self.assertEqual(info["height"], 5)
            self.assertEqual(info["samples"]["2,2"], "#2154ce")

            # Inject into .drawio XML with auto-aspect height="0"
            raw_drawio = td_p / "in.drawio"
            raw_drawio.write_text(
                f'<mxfile><diagram id="d"><mxGraphModel background="#ffffff"><root>'
                f'<mxCell id="0"/><mxCell id="1" parent="0"/>'
                f'<mxCell id="shot" value="" style="shape=image;html=1;imageAspect=0;image={{{{IMAGE:{cropped_png}}}}};" vertex="1" parent="1">'
                f'<mxGeometry x="20" y="20" width="200" height="0" as="geometry"/></mxCell>'
                f"</root></mxGraphModel></diagram></mxfile>",
                encoding="utf-8",
            )
            injected_drawio = td_p / "out.drawio"
            subprocess.check_call([sys.executable, str(TOOL), "inject-images", str(raw_drawio), "-o", str(injected_drawio)])
            injected_text = injected_drawio.read_text(encoding="utf-8")
            self.assertIn("image=data:image/png,iVBOR", injected_text)
            self.assertNotIn(";base64,", injected_text)
            self.assertIn('height="100"', injected_text)

    def test_extract_xml_from_bundled_sample(self) -> None:
        sample = REPO / "skills/explanatory-diagrams/samples/before-after-split/before-after-split.drawio.svg"
        xml = drawio_tool.extract_mxfile_xml(sample)
        self.assertIn("<mxGraphModel", xml)


if __name__ == "__main__":
    unittest.main()
