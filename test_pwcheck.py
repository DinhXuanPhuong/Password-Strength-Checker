import unittest
from pwcheck import analyze

class T(unittest.TestCase):
    def test_common(self): self.assertEqual(analyze("password")["rating"], "Rất yếu")
    def test_short(self): self.assertIn(analyze("abc")["rating"], ("Rất yếu", "Yếu"))
    def test_strong(self): self.assertIn(analyze("T7#kd9!Qw2$Lm8")["rating"], ("Mạnh", "Rất mạnh"))
    def test_sequence_penalty(self): self.assertLess(analyze("Abcdef12345!")["entropy"], analyze("Xqvbnt58261!")["entropy"])
    def test_empty(self): self.assertEqual(analyze("")["rating"], "Rỗng")

if __name__ == "__main__": unittest.main()
