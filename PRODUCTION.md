# Production from a place name

An agent with browsing and local execution can accept a place name, infer the scope, research it and generate a study without the user editing a JSON file. Follow UNIVERSAL.md for editorial direction. For every new subject consult original sources, resolve place names, date each event, check rights and note uncertainty. Follow PACK.md and examples/kyoto.json to write a fresh scene file outside the source directory. Prefer that agent route. Never send prompts to a paid API without authorization.

## Narration

Read [VOICE.md](VOICE.md) for local English synthesis. Automatic mode selects Aiden when the matching local Qwen model is present. Windows speech requirements below apply only to the system fallback.

## Install
Use Python 3.12, Blender 4.5, FFmpeg and FFprobe on PATH and run python -m pip install -r requirements.txt. Windows voice generation uses PowerShell 7 (pwsh), System.Speech and a local English male voice. HISTORY_BLENDER and HISTORY_PS can specify absolute executable paths. On any platform substitute recorded phrase clips with --voice-dir DIR containing line0.wav, line1.wav and so on, in reading order.

## Run
- Offline demonstration, 12 seconds, 360 by 640: python produce.py Kyoto --width 360 --out out/kyoto
- Researched scene file: python produce.py path/to/city.json --width 720 --out out/city
- Optional online research: python produce.py "Lisbon" --scope city --seconds 62 --online --model MODEL_ID --out out/lisbon

The optional online path needs a supported Responses API web search model and OPENAI_API_KEY in the environment. This sends the subject and scene schema to OpenAI and may incur charges. Never put keys in the project. The response must cite retrieved URLs. Inspect every source, event, date and geometry before publication. If generation fails, review the saved research.json if present and rerun the corrected pack to a fresh output. Without --online, unknown names create a planning brief and exit for the agent to research. Kyoto is a short landmark demonstration only.

Output includes study.mp4, model.blend, PNG frames, plan.json, captions.srt and sources.txt. Reuse --resume only with unchanged inputs and complete narration clips. Use a fresh directory after changing code, voice or content. Run python test_production.py and python test_universal.py.

This renderer produces illustrative building studies, including staged assembly, roads, towers, vegetation, simple water, camera movement and speech. It does not automatically reconstruct precise historical geography, render maps between sites, create detailed populations, ships, disasters, music or sound effects. Add those layers separately before calling a film finished. Review the film on a phone, verify subtitles, review transitions and retain a clear reconstruction notice. No automatic publishing.

## Windows scenic option

Run python produce.py Kyoto --scenic --width 720 --out out/pond on Windows with PowerShell 7, a local English male speech voice and desktop OpenGL 3.3. No Blender installation is required for this route. For the equivalent file input use examples/pond.json. This path writes the MP4 directly without model.blend or PNG frames. Use --voice-dir with an existing local recording for each phrase to replace Windows speech.

The procedural pond landscape is opt-in via landscape set to pond. Do not use it as an accurate map or transplant it to unrelated places. The scenic route supports box buildings, hip and flat roofs, trees, roads, flat water at the world origin and rubble. Use Blender for towers, pyramids and domes. The example effect embers fades at the world origin and regild brightens the gold material. These are illustrative shader effects. Synthetic ambience and assembly cues are mixed locally. No optical simulation, historical survey or audio clearance is implied.

If the scenic preview fails to start, check the graphics driver, available memory and desktop access. Try the standard Blender example instead. Use a fresh output path when switching renderers. Check the voice selection printed by the local speech engine. If a phrase exceeds its allotted time, shorten it or lengthen the scene. Do not remove the evidence check to force an export.
