"""สีและลวดลาย (art.py) กับธีมหน้าต่าง (theme.py)."""

import struct
import tkinter as tk
import unittest
import zlib

from poe_price import art, overlay, theme


class TestArt(unittest.TestCase):
    def test_backdrop_is_complete_and_symmetric(self):
        for w, h in ((40, 20), (41, 20), (40, 21), (41, 21)):
            head = b"P6 %d %d 255 " % (w, h)
            data = art.backdrop(w, h)
            self.assertTrue(data.startswith(head))
            pixels = data[len(head):]
            self.assertEqual(len(pixels), 3 * w * h)
            rows = [pixels[i:i + 3 * w] for i in range(0, len(pixels), 3 * w)]
            self.assertEqual(rows, rows[::-1])
            self.assertEqual(rows[0][:3], rows[0][-3:])

    def test_png_holds_every_pixel(self):
        data = art.png(9, art.draw(9, art.emblem(9)))
        size = struct.unpack(">I", data[33:37])[0]
        self.assertEqual(len(zlib.decompress(data[41:41 + size])), 9 * (1 + 4 * 9))

    def test_no_colour_is_the_transparent_key(self):
        # สีเดียวกับสีคีย์ = ตรงนั้นทะลุเห็นเกมและคลิกทะลุ
        colours = [v for v in vars(art).values() if isinstance(v, str) and v.startswith("#")]
        self.assertGreater(len(colours), 10)
        self.assertNotIn(overlay._TRANSPARENT_KEY, colours + [overlay._EDGE])


class TestTheme(unittest.TestCase):
    def test_each_root_gets_its_own_theme(self):
        # รูปของธีมผูกกับ root: เปิดโปรแกรมรอบสองใน process เดิมต้องไม่ใช้รูปที่ตายไปแล้ว
        for _ in range(2):
            try:
                root = tk.Tk()
            except tk.TclError:
                self.skipTest("no display")
            root.withdraw()
            try:
                for _ in range(2):  # หน้าต่างที่สองใช้ธีมเดิม ไม่สร้างซ้ำ
                    win = tk.Toplevel(root)
                    win.withdraw()
                    style = theme.dress(win)
                    self.assertEqual(style.theme_use(), "gildveil")
                    tk.ttk.Checkbutton(win, text="x").pack()
                    theme.Banner(win, "x").pack(fill="x")
                    win.update()
                    win.destroy()
            finally:
                root.destroy()

    def test_window_stays_invisible_until_revealed(self):
        # ไม่งั้นเห็นกล่องขาวเปล่าวูบหนึ่งทุกครั้งที่เปิด. หน้าต่างที่ปิดก่อนถึงเวลาโชว์ต้องไม่ error
        try:
            root = tk.Tk()
        except tk.TclError:
            self.skipTest("no display")
        root.withdraw()
        errors = []
        root.report_callback_exception = lambda *e: errors.append(e)
        try:
            win, closed = tk.Toplevel(root), tk.Toplevel(root)
            for w in (win, closed):
                w.withdraw()
                theme.dress(w)
                self.assertEqual(float(w.attributes("-alpha")), 0)
                theme.reveal(w)
            closed.destroy()
            done = tk.BooleanVar(root)
            root.after(theme.SHOW_MS + 50, done.set, True)
            root.wait_variable(done)
            self.assertEqual(float(win.attributes("-alpha")), 1)
            self.assertEqual(errors, [])
        finally:
            root.destroy()

    def test_banner_name_fits_narrow_window(self):
        try:
            root = tk.Tk()
        except tk.TclError:
            self.skipTest("no display")
        root.withdraw()
        try:
            banner = theme.Banner(root, "x")
            for width in (420, 560, 900):
                banner._paint(round(width * banner._s), round(104 * banner._s))
                left, _, right, _ = banner.bbox(*[i for i in banner.find_all() if banner.type(i) == "text"])
                self.assertGreaterEqual(left, 0)
                self.assertLessEqual(right, round(width * banner._s))
        finally:
            root.destroy()


if __name__ == "__main__":
    unittest.main()
