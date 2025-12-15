import unittest

from variants.variant01 import count_words_starting_with_e
from variants.variant02 import replace_colons_with_percent
from variants.variant03 import remove_dots
from variants.variant04 import replace_a_with_o
from variants.variant05 import to_lowercase
from variants.variant06 import remove_a
from variants.variant07 import star_p_in_first_half
from variants.variant08 import count_words_before_dot
from variants.variant09 import count_word_occurrences
from variants.variant10 import capitalize_each_word
from variants.variant11 import longest_n_and_replace_exclamations
from variants.variant12 import words_ending_with_ya
from variants.variant13 import inside_parentheses
from variants.variant14 import words_starting_a_or_ending_ya
from variants.variant15 import count_t


class VariantsTest(unittest.TestCase):
    def test_variant01(self):
        text = "Енот ел еду еле еле"
        self.assertEqual(5, count_words_starting_with_e(text))

    def test_variant02(self):
        new_text, count = replace_colons_with_percent("a:b::c")
        self.assertEqual("a%b%%c", new_text)
        self.assertEqual(3, count)

    def test_variant03(self):
        new_text, count = remove_dots("a.b.c")
        self.assertEqual("abc", new_text)
        self.assertEqual(2, count)

    def test_variant04(self):
        new_text, count, length = replace_a_with_o("мама")
        self.assertEqual("момо", new_text)
        self.assertEqual(2, count)
        self.assertEqual(4, length)

    def test_variant05(self):
        self.assertEqual("test", to_lowercase("TeSt"))

    def test_variant06(self):
        new_text, count = remove_a("абракадабра")
        self.assertEqual("бркдбр", new_text)
        self.assertEqual(5, count)

    def test_variant07(self):
        self.assertEqual("**ппп", star_p_in_first_half("ппппп"))

    def test_variant08(self):
        self.assertEqual(2, count_words_before_dot("Это тест."))

    def test_variant09(self):
        self.assertEqual(3, count_word_occurrences("раз два раз три раз", "раз"))

    def test_variant10(self):
        self.assertEqual("Hello World", capitalize_each_word("hello WoRLd"))

    def test_variant11(self):
        max_n, new_text = longest_n_and_replace_exclamations("нннaнн!!")
        self.assertEqual(3, max_n)
        self.assertEqual("нннaнн..", new_text)

    def test_variant12(self):
        self.assertEqual(["семья", "друзья"], words_ending_with_ya("семья друзья кот"))

    def test_variant13(self):
        self.assertEqual("def", inside_parentheses("abc(def)ghi"))

    def test_variant14(self):
        words = words_starting_a_or_ending_ya("арбуз березка земля ягода аллея")
        self.assertEqual(["арбуз", "земля", "аллея"], words)

    def test_variant15(self):
        self.assertEqual(4, count_t("тест тот"))


if __name__ == "__main__":
    unittest.main()

