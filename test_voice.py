import unittest
from pathlib import Path
import json,tempfile
import numpy as np
from qwen_cpu import snapshot,bf,norm,save,Voice

class VoiceChecks(unittest.TestCase):
 def test_unknown_snapshot(self):
  with tempfile.TemporaryDirectory() as folder:
   with self.assertRaises(FileNotFoundError):snapshot(folder)
 def test_reject_other_models(self):
  with tempfile.TemporaryDirectory() as folder:
   p=Path(folder)
   (p/'speech_tokenizer').mkdir()
   for f in ['vocab.json','merges.txt','model.safetensors','speech_tokenizer/model.safetensors']:(p/f).touch()
   (p/'config.json').write_text(json.dumps({'tts_model_type':'base'}))
   with self.assertRaises(FileNotFoundError):snapshot(p)
 def test_bfloat(self):
  np.testing.assert_array_equal(bf([0x3f80,0xc000]),[1.,-2.])
 def test_norm(self):
  x=norm(np.array([[1.,1.],[0.,0.]],'f'))
  self.assertTrue(np.isfinite(x).all())
 def test_english(self):
  with self.assertRaises(ValueError):Voice.tokens(None,'東京')
if __name__=='__main__':unittest.main()
