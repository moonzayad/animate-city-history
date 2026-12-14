# History3D

Build short, dated 3D studies of cities, landmarks, countries, civilizations and empires. An agent can research a new subject and write a scene pack. The offline Kyoto example works without an API key.

![Three rendered frames showing the Golden Pavilion site, staged reconstruction and completed pavilion](docs/kyoto.png)

*Kyoto, Japan. Selected frames from the 12-second Windows example. The [City of Kyoto account](https://ja.kyoto.travel/komafuda/show.php?id=2251&lang=en) supports the events. The landscape, dimensions, reconstruction sequence and effects are artistic approximations.*

## One-command preview

With dependencies installed, run `python cityfilm.py Kyoto`. This creates a 12-second Golden Pavilion study using a local pack. For your own researched cities run `python cityfilm.py "City name" --packs ./packs`. The [production guide](CRAFT.md) covers optional online research, period maps, character and vessel sources, natural audio and the limits of the effects.

## Quick start

[MIT License](LICENSE) � [Voice setup](VOICE.md) � [Agent workflow](SKILL.md)

Use Python 3.12 and FFmpeg including FFprobe on PATH. Use [local Qwen Aiden narration](VOICE.md), install PowerShell 7 with an English male Windows voice, or supply your own narration clips. Pick one renderer below. Use a new output directory each time.

~~~powershell
python -m pip install -r requirements.txt
python produce.py Kyoto --scenic --width 720 --out out/pond
~~~

The scenic example needs Windows, a desktop session and hardware OpenGL 3.3. Open out/pond/study.mp4. Captions, the scene description and sources are in the same folder. Use the Blender route for a portable editable scene.

~~~sh
python produce.py Kyoto --width 360 --out out/blender --voice-dir clips
~~~

The second command needs Blender 4.5 on PATH and clips/line0.wav through clips/line2.wav, one for each phrase in examples/kyoto.json. On Windows with PowerShell 7 and System.Speech, omit --voice-dir for automatic narration.

| Route | Output | Limits |
| --- | --- | --- |
| Windows scenic | Moving camera, layered architecture, rippling reflections, shadow maps, synthesized sound, MP4 | Stylized geometry. The supplied garden is specific to the Kyoto study. |
| Blender | Editable model, PNG sequence, speech and MP4 | Simplified block geometry. No scenic water shader. |
| Research | Agent-authored or optional web API scene pack | Check every date, location, historical interpretation and licence before release. |

## Modern construction study

See [machinery and camera setup](HIGHRISE.md) for a separate 16-second Windows high-rise demonstration.

For local Aiden-based demos, run `python local_run.py check`, then `python local_run.py tower` or `python local_run.py kyoto`. Use `python local_run.py pack path/to/reviewed.json` for a locally researched scene. These commands do not call a remote service. Output goes into a new folder under out. The check verifies the local voice files, FFmpeg, FFprobe and a geometry test. The Windows demos also require a desktop OpenGL session.

## Make another place

Give an agent with browser access, local Python and rendering tools this request.

> Use History3D to make a 60-second vertical study of Lisbon. Research each period, prepare the scene pack and render it. Keep an identifiable landmark in view and show only supported changes. Deliver the MP4, captions, sources and limitations.

Start from [the agent instructions](SKILL.md), [production guide](PRODUCTION.md) and [scene format](PACK.md). A place name alone in the offline CLI produces a research brief for an unknown place. Use the agent or an explicitly enabled API to obtain the missing facts. The optional paid API has fixture tests only. Do not assume that a passing test establishes authenticity.

## Project notes

[Contributing](CONTRIBUTING.md) � [Security](SECURITY.md) � [Release checks](RELEASE.md) � [Distribution status](NOTICE.md)

This is a development preview. Exact historic geography, crowds, vessels and full documentaries require additional data and editing. No publishing service is connected.


## Research utilities


Use Python 3.12. The audit and map importer have no external dependencies.

```sh
python history.py doctor
python -m unittest discover -s tests -v
python history.py audit examples/london.json
python history.py osm examples/fixture.osm --year 2020 --out example-map.json
```

The XML fixture is invented. The London file contains two event records only. Running the audit with --strict on either example should fail. A successful audit only checks declarations. It cannot independently authenticate sources, reviewer identity, geometry, copyright or the historical content of a frame.

### Research and geography

Create a JSON document with fps, sources and ordered shots as in examples/london.json. Each shot has year, seconds and features. Negative years denote BCE. Use a unique source key for each dated claim, with url, locator, supports, from and to. The range is when the evidence applies. For strict review provide an actual reviewer, rights_checked on each source and reviewed_geometry on each feature. Never auto-fill approval fields. Record separately uncertainties about missing alleys, roof colour, scale, transport or crowd behaviour. Do not infer a whole city from two event records.

For each building, ship or vehicle supply form, material and period bounds. A 1676 street plan does not establish the street layout before the 1666 fire. See [Layers of London](https://www.layersoflondon.org/map/overlays/ogilby-and-morgan-1676). Verify dates against relevant museum collections and compare independent records. Treat present-day roads only as a registration aid. With no period evidence, omit the object or publish only as a clearly disclosed illustration when appropriate.

Import a trusted small OSM XML extract with its actual snapshot year. Use UTF-8. The importer supports simple ways, uses a local flat approximation in metres and skips relations. It does not derive elevations, complex polygons, historical roads or construction dates. Preserve [OpenStreetMap attribution and licence information](https://www.openstreetmap.org/copyright) for actual OSM data. The importer does not download anything.

### Native London edition

See [the V11 guide](v11/README.md) for the Blender timeline, rebuilt crowd, 27 reusable objects, cloth, gas, water and audio. Run python v11/pipeline.py check before building. The source distribution includes portable numeric scene data. The separate project archive includes the editable Blender files and OpenVDB cache. The standard preset is a working render. Review all factual claims independently.

### Earlier Windows London example

Install dependencies into an isolated virtual environment. Use a fresh copy of legacy for every render. This example needs Windows, Media Foundation, Georgia, Arial and desktop OpenGL 3.3. In a copy of this repository:

```sh
python -m pip install -r requirements.txt
python windows_test.py
cd legacy
python -X utf8 river.py check
python -X utf8 river.py
```

Check makes a 20-frame contact sheet. The last command renders two 140-second London examples with original synthesized audio. It does not use the JSON map. The frame renderer uses approximate geography, stylised forms, simplified crowd motion and repeated designs. Some captions describe representative scenes. The overlay discloses illustration. No Blender rig is in this renderer. Keep master copies free of outputs.

### Blender planning and long videos

Use Blender 4.3 or later with FFmpeg and FFprobe on PATH, including libx264 and AAC. The experimental planning route reads simple road and building polygons. It creates a Geometry Nodes extrusion, procedural material roughness and bump, and a moving camera. The synthetic example also enables a simplified armature and falling rigid body. It is a motion test, not a populated historical simulation. Other feature types deliberately stop the render. This generic blockout route does not consume the London-specific assets or effects.

```sh
python history.py render examples/demo.json --out out
python history.py join part1.mp4 part2.mp4 --out full.mp4
```

Render builds silent chapter drafts with an AAC silence track. Use join for finished chapters with real audio. Inputs must be compatible local MP4s with one video stream followed by one audio stream. Keep dimensions, frame rate, codecs, audio format and time bases identical. The join checks stream metadata, output duration and decode. Check chapter transitions, timestamps and sound by ear. Work in a fresh directory for each final export. Completed chapters are cached by manifest, scene scripts and shot index. Blender skips existing PNGs. Discard an incomplete frame before resuming. Allow enough disk for PNG sequences and temporary copies. No fixed total film duration is imposed.

## Verification and release

Local checks passed on Windows for the Python tests, 20-panel OpenGL preview and a 300-second 320x180 synthetic motion test at 24 fps with a tone. Windows integration passed with Blender 4.5.17 LTS and FFmpeg/FFprobe 6.0. The synthetic demo rendered 72 frames at 1280x720. Run blender -b PATH_TO_DEMO.blend --python-exit-code 1 -P check_scene.py to check the saved demo. A 100-copy assembly test produced 7200 frames with video and audio both exactly 300 seconds. This checks timing only. The short synthetic integration test is independent from the V11 native London animation. CI definitions do not prove remote success. The software uses the [MIT License](LICENSE). Review asset rights, repeat the Blender and FFmpeg checks on target hardware and inspect the actual outputs. Never include secrets or private research in a public checkout.

### Historical plans

Use python mapcheck.py PLAN.json on a dated plan with measured coordinates. Follow tests/test_map.py for the input structure. Use real surveyed landmarks, projected coordinates in consistent units and a justified tolerance. Give at least three non-collinear fit anchors and two independent holdouts. Record the error and reject failed fits. Perspective prints and panoramas are for relative orientation only. V11 has no surveyed registration and is excluded from strict geographic claims.
