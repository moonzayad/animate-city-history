# Dated site studies

## Run

Install the dependencies in README.md. Use Python 3.12, FFmpeg and FFprobe. On Windows with the local Qwen checkpoint, run the following from the repository root.

~~~powershell
python cityfilm.py Kyoto
python cityfilm.py "Your City" --packs .\packs --out out\study
~~~

The built-in Kyoto shortcut produces a 12-second Golden Pavilion study. The Windows example uses OpenGL. Other systems use the simplified Blender pack. An exact subject match in a supplied pack directory enables offline rendering of another place. Set renderer to scenic in a compatible Windows pack to use its crew and effects. Use the Blender route for domes and pyramids. Select --voice-dir with numbered clips if local speech is unavailable. New output directories are required.

With no match, the command uses online research only when both OPENAI_API_KEY and HISTORY_MODEL are configured. This sends the subject and scene instructions to the configured OpenAI API and may incur charges. Keep credentials out of the repository. The online route needs Blender. Without configuration it produces only a research brief. Never describe a brief as a movie or a source URL as proof of a reconstruction. Validate dates, footage, map provenance, speech and recording rights before publishing. The command never posts content.

## Geography

A locator object on the pack or scene accepts title, points and optional features. Each point has name, lat, lon and a source URL. The first point is highlighted. Use a separate locator per site when travelling. The local projection supports short distances, up to an 80 km span. The example contains modern location references to Kinkaku-ji, Nijo Castle and Kyoto Station. They orient the viewer. They do not delineate 1950 land ownership. The inset marked SITE PLAN represents the local artistic model.

For roads, rivers and boundaries supply GeoJSON LineString features in longitude, latitude order. Each properties object must include kind (road, river or boundary), from, to and source. Only lines valid for the chapter year are drawn. Document the digitization and confirm historical alignment independently. No historic boundary data is bundled. Never replace missing evidence with present-day streets. Review labels for overlap.

## Motion and materials

The Windows renderer supports a scene light pair of start and finish warmth from 0 to 1, mist from 0 to 1, dynamic shadow direction, grain and patina, moving embers and reflections. These are artistic treatments. The Blender renderer uses procedural noise, bump maps and material-specific roughness and metallic values. Both routes use simplified meshes.

Use examples/pond.json for crew fields. Foot planting uses a two-segment leg with a prescribed stride. Set a level walking surface and review the full path. Work is a looping hand-tool gesture. People, clothing, paths, staging, lighting, tools and construction timings in the example are inferred.

The models list accepts a model name, site matching the scene, period as an inclusive two-year range, source URL, origin in local XYZ, scale, heading in degrees and optional speed in units per second. Choose barge, cog, wherry or steamer on water. For costumes use roman, saxon, tudor, stuart, victorian or modern with an optional lift or carry prefix. These London studies do not establish suitability elsewhere. Supply evidence for each use. Review waterlines, clearance, clothing and travel paths manually. Reuse the high-rise renderer only for contemporary engineering illustrations.

Dynamics entries accept kind, origin and span. Snow uses drifting particles. Flood uses a rising plane. Debris uses gravity until a horizontal ground plane is reached. Flood and debris require a positive height. These effects have no fluid solver, contact with surrounding geometry or structural failure analysis. Pair effects with dated evidence and a separate aftermath.

## Audio and checks

Pass --recordings DIRECTORY with rights-cleared scene0.wav, scene1.wav and so on, each at least as long as the scene. Supplied recordings replace the synthesized effects bed for that scene. Missing clips retain synthesis. Speech stays separate. Preserve the recording licences alongside production notes.

Run python test_craft.py after setup. This checks projection, time filtering, all 22 bundled motion and vessel variants, actor stance, particle geometry and recording replacement when FFmpeg is present. The sample tests use synthetic data. A human must review all historical claims and listen to the final master.
