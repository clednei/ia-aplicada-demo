import unittest
from pathlib import Path
from unittest.mock import Mock
from assistente import answer, retrieve, SEM_EVIDENCIA

BASE = Path(__file__).resolve().parents[1] / "knowledge"

class AssistantTest(unittest.TestCase):
    def test_retrieve(self):
        self.assertEqual(retrieve("prazo de suporte", BASE)[0][0], "politica.txt")

    def test_unknown_does_not_call_model(self):
        model = Mock()
        self.assertEqual(answer("astronomia", BASE, "demo", model), SEM_EVIDENCIA)
        model.assert_not_called()

    def test_valid_reference(self):
        model = Mock(return_value="Dois dias úteis [1].")
        result = answer("prazo de suporte", BASE, "demo", model)
        self.assertIn("politica.txt", result)
        self.assertIn("Dois dias úteis", result)

    def test_invalid_reference(self):
        model = Mock(return_value="Resposta [99]")
        self.assertEqual(answer("prazo de suporte", BASE, "demo", model), SEM_EVIDENCIA)

    def test_no_reference(self):
        self.assertEqual(answer("prazo de suporte", BASE, "demo", Mock(return_value="Resposta sem fonte")), SEM_EVIDENCIA)

    def test_empty_question(self):
        with self.assertRaises(ValueError):
            answer("", BASE, "demo", Mock())
