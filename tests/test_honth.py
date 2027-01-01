"""Lips from the words, eyes of another head, a blink (bie/brain/honth.py; NIYAM TG-226; 1 January 2027)."""
import unittest

from bie.brain import honth


class LipsFromTheWords(unittest.TestCase):
    def test_a_letter_is_a_syllable(self):
        self.assertEqual([s for s, _ in honth.akshar("पानी")], ["band", "khula", "aadha"])      # the lips meet, aa, ee
        self.assertEqual([s for s, _ in honth.akshar("आम")], ["khula", "band", "aadha"])
        self.assertLess(honth.akshar("कम")[-1][1], honth.akshar("मक")[1][1])                     # the last letter's own "a" is not said
        self.assertEqual(honth.akshar("हाँ, ठीक")[1][0], "band")                                 # a comma is a rest

    def test_the_mouth_is_shut_where_the_voice_rests(self):
        loud = [0.0] * 10 + [0.5] * 40 + [0.0] * 20 + [0.5] * 30 + [0.0] * 10
        heard = honth.bole(loud, 0.02)
        self.assertEqual(heard, [(0.2, 1.0), (1.4, 2.0)])
        marks = honth.shakal("गाड़ी आगे जाती है आज रात", 2.2, heard)
        at = lambda t: next(s for q, s in reversed(marks) if q <= t)
        self.assertEqual([at(t) for t in (0.1, 1.2, 2.1)], ["band"] * 3)
        self.assertIn(at(0.5), ("aadha", "khula"))

    def test_no_shape_comes_twice_running_or_for_a_blink_of_time(self):
        for text, dur in (("इसे टिकाऊ इसलिए कहा, क्योंकि RuBP और CO₂ मिलकर पहले छह कार्बन का एक मॉलिक्यूल बनाते हैं।", 8.5), ("म", 0.4), ("", 1.0), ("बाबा भाप पापा मामा", 1.1)):
            marks = honth.shakal(text, dur)
            self.assertEqual(marks[0], (0.0, "band"))
            self.assertTrue(all(a[1] != b[1] and a[0] < b[0] for a, b in zip(marks, marks[1:])), (text, marks))
            self.assertTrue(all(b[0] - a[0] >= 0.05 for a, b in zip(marks[1:], marks[2:])), (text, marks))
            self.assertLess(marks[-1][0], dur + 0.001)
        self.assertEqual(honth.shakal("पानी गिरता है।", 2.0)[-1][1], "band")

    def test_blinks_are_rare_and_the_same_every_time(self):
        a = honth.palken(30, 3)
        self.assertEqual(a, honth.palken(30, 3))
        self.assertNotEqual(a, honth.palken(30, 4))
        self.assertTrue(6 <= len(a) <= 14 and all(2.0 < y[0] - x[0] < 5.0 for x, y in zip(a, a[1:])))


class OneFaceOfTwo(unittest.TestCase):
    def head(self, eyes, mouth, move=0):
        from PIL import Image, ImageDraw
        im = Image.new("RGBA", (120, 120), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.ellipse((10 + move, 5, 110 + move, 115), fill=(180, 120, 80, 255))
        d.rectangle((14 + move, 30, 40 + move, 60), fill=(30, 30, 30, 255))                       # the hair, which no feeling moves
        d.rectangle((70 + move, 35, 90 + move, 45), fill=eyes)
        d.rectangle((70 + move, 85, 90 + move, 95), fill=mouth)
        return im

    def test_the_eyes_of_one_and_the_mouth_of_another(self):
        red, blue = (255, 0, 0, 255), (0, 0, 255, 255)
        got = honth.jodo(self.head(red, red), self.head(blue, blue))
        self.assertEqual((got.getpixel((80, 40)), got.getpixel((80, 90))), (blue, red))
        with self.assertRaises(ValueError):
            honth.jodo(self.head(red, red), self.head(red, red).resize((60, 60)))

    def test_heads_are_laid_on_the_first_to_a_hair(self):
        red = (255, 0, 0, 255)
        laid = honth.milao({"aam": self.head(red, red), "bol": self.head(red, (0, 0, 0, 255), move=3)})
        self.assertEqual(laid["bol"].getpixel((15, 45)), (30, 30, 30, 255))
        self.assertEqual(laid["bol"].getpixel((80, 90)), (0, 0, 0, 255))


if __name__ == "__main__":
    unittest.main()
