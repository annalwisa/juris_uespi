import unittest

from chatbot.faq import get_faq_response


class TestFaqFaltas(unittest.TestCase):
    def test_resposta_padrao_cita_artigo_e_exemplo(self):
        reply = get_faq_response("Qual o limite de faltas para não reprovar?")
        self.assertIsNotNone(reply)
        assert reply is not None
        self.assertIn("Art. 67", reply)
        self.assertIn("75%", reply)
        self.assertIn("25%", reply)
        self.assertIn("60 h", reply)
        self.assertIn("15 faltas", reply)
        self.assertNotIn("artigo exato", reply.lower())


if __name__ == "__main__":
    unittest.main()
