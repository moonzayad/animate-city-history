# Local male narration

The English CPU backend reads the **Qwen3-TTS 12Hz 0.6B CustomVoice** checkpoint from a local directory. It runs using NumPy. No audio or text is sent to a voice service. Obtain the [checkpoint](https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice) separately and consult its terms. Use only trusted local weights. No model, API key, recording or speaker clone is bundled.

## Select a voice

~~~powershell
python produce.py Kyoto --scenic --voice aiden --out out/aiden
python produce.py Kyoto --scenic --voice ryan --seed 42 --out out/ryan
~~~

On a machine without desktop Windows OpenGL, omit --scenic and install Blender. Use --qwen-dir followed by the snapshot directory to override the standard Hugging Face cache. Include the speech_tokenizer folder. The 1.7B and Base checkpoints are incompatible with this small backend.

Automatic mode looks for a local compatible snapshot, then chooses Aiden. With no matching weights it uses system speech, which requires PowerShell 7 and Windows System.Speech. Explicit --voice aiden or --voice ryan never substitutes a different speaker. Use --voice system for the previous Windows path. Alternatively supply --voice-dir pointing at numbered WAVs.

Use short ASCII English phrases, spell out dates and symbols, and audition every clip. CPU synthesis can be slower than playback and needs several GB of free RAM. Long generations can be cut off by the model. The runner rejects missing end tokens and silent audio. Change the seed, shorten the phrase or extend the scene if necessary. Technical checks do not detect mispronounced words. Start in a fresh output folder to change a voice. Never reuse a different speaker’s clips with --resume.

The independent CPU implementation targets this single checkpoint architecture. It implements English tokenization, cached attention, residual acoustic prediction and waveform decoding. It does not offer voice cloning, style prompts or multilingual support. Synthesis varies by hardware and seed. Use --voice-dir for studio recordings or other languages.
