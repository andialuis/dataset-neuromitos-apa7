"""Suite de pruebas unitarias para dataset-neuromitos-apa7."""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import validar_dataset as vd  # noqa: E402


class TestDatasetNeuromitos(unittest.TestCase):
    def test_integridad_completa_offline(self):
        total, bib_entries = vd.validate_all()
        self.assertEqual(total, 21)
        self.assertGreaterEqual(len(bib_entries), 32)


if __name__ == "__main__":
    unittest.main()
