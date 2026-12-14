# London through time | V11

A 140-second vertical illustrated history with continuous camera travel. The chronology starts at the Thames before Roman London and ends at the modern skyline. Use the original references below for research. This edition is a stylised educational model. No building is a survey-grade reconstruction.

## Reproduce the film

Extract the whole package. London.blend uses paths relative to the gas/data directory. Use Blender 4.5 LTS with Cycles, Python 3.12, FFmpeg with libx264 and AAC, and FFprobe. Put the executables on PATH. Keep the production master intact and make a working copy before rendering. From the repository root, activate an isolated Python environment and run

```sh
python v11/pipeline.py setup
python v11/pipeline.py check
python v11/pipeline.py build
python v11/pipeline.py render --preset standard
python v11/pipeline.py review --preset standard
python v11/pipeline.py encode --preset standard
```

The setup command installs NumPy and Pillow into the active interpreter. Supply Blender and FFmpeg separately. The build step uses scene.npz and baked.npz, rebuilds the gas cache, creates London.blend and Assets.blend, and needs no network. Skip build if using the supplied Blender project with its VDB cache intact. Start with draft for camera checks. The "all" command builds, renders, reviews and encodes sequentially. For an interrupted render run render again with the same preset and input files. Start from a fresh working folder after a scene change. Rebuilding can change the blend hash.

| Preset | Native frame | Frames/s | Cycles samples |
| --- | --- | --- | --- |
| draft | 324 x 576 | 4 | 1 |
| standard | 540 x 960 | 12 | 1 |
| cinema | 1080 x 1920 | 24 | 12 |

The edit scales frames to 1080 x 1920 before adding captions. Matching that output size does not create extra detail. Native.py uses a progressive frame order so the first 140 samples cover the entire film. Standard is a denoised working render. Cinema needs substantially more resources. No claim of testing every preset or operating system.

## Scene and reuse

Open London.blend and check frames 313, 673, 1249, 1537, 1801, 2209, 2785 and 3337 in rendered view. Scrub to see rigid elements assemble in sequence. The renderer script sets exposure and quality. The caption layer, water glints, light snowfall, fire grading, atmosphere and sound mix are postproduction elements. Open Assets.blend to append five structures, four boat designs and 18 character studies covering walking, lifting and carrying in six wardrobes. The assets are original parametric meshes. Catalog poses loop in place. A limited cast shares faces, proportions and some clothing. Use them at the intended distances.

The gas cache uses one 72-frame Mantaflow exercise retimed at 41 positions. Fire is illustrative, falling material uses keyframes, and it does not simulate structural failure or actual fire progression. Spectral ocean waves give way to a keyed ice surface. Wake marks move with vessels. The cog sail uses sampled Blender cloth. Character clothes follow the articulated skeleton, without a garment solver. The original score and location effects are synthesised.

For source changes, run Blender with -b --factory-startup --python-exit-code 1 -P bake.py from v11 to regenerate baked.npz. Only the optional layout exporter requires Windows with OpenGL and Media Foundation. Run python export.py from v11 after changing river.py, eras.py or town.py. Do not run river.py as the native production entry point. Its older preview path is retained to export geometry and camera data. Regenerate catalogues after changing props.

## Evidence and review

The opening is a visual question. Dates compress long transitions, and construction close views use one representative lot. The frame following 1863 shows the skyline over the railway era rather than an excavated subway site. The Great Fire sequence shows the City generally. It does not locate the bakery to a particular model. The print souvenir caption describes a documented activity during the fair. There is no assertion that a particular stall is the original printing booth.

- Great Fire timing, origin and easterly wind https://www.londonmuseum.org.uk/collections/v/object-102110/the-great-fire-of-london-1666/
- Printed frost fair keepsake https://www.londonmuseum.org.uk/collections/v/object-471726/thamasiss-advice/
- The merchant scene represents a general port. The cog comparison is medieval. The wherry, loading gestures and clothes are illustrative. A modern survey cannot establish the historic course of a street.


## Map checks and editorial limits

- Braun, London, 1572. https://commons.wikimedia.org/wiki/File:Braun_London_UBHD.jpg . The Thames separates the City and Southwark. Westminster lies upstream to the west. The bridge crosses to the south bank and the Tower sits downstream on the north bank. The film compresses this broad sweep into a shallow river bend. The dense street network and southern approach are simplified.
- Hollar, 1666. https://commons.wikimedia.org/wiki/File:Map.London.gutted.1666.jpg . Checked the relative sequence of St Paul's, the bridge and the Tower. The northern burn area extends mainly west of the bridge. The film groups the main fire in x = -12 to +4 and keeps the Tower at +15. This does not trace the fire perimeter. The domed cathedral belongs to the rebuilding sequence.
- The scene uses artistic units. Westminster -41, cathedral -15, bridge 0, Tower +15. These landmarks were reviewed for order only. No georeferencing, property-level survey, archaeological street reconstruction, measured shoreline or verified sightlines. Earlier and later layouts remain conjectural. Do not describe any era as a precise replica.
- Roman stone cargo reference https://www.londonmuseum.org.uk/collections/v/object-26422/boat/ . The hull is a simplified interpretation.
- Medieval ship comparison https://www.dsm.museum/en/museum/exhibitions/bremen-cog . A continental comparison. The sail and castle are illustrative. The wherry and steamer are generic types. Rigging, deck equipment and specific vessels need further archival work.
- Garment reference https://www.londonmuseum.org.uk/collections/v/object-32940/hose/ . The figures use a shared gait and stylised silhouettes. No face scans or documented individual outfits. Medieval and Tudor crowds share one wardrobe. These are wide-shot extras.
- The frost fair reference depicts Temple Stairs. Stalls and activities are representative. The bridge framing and positions are artistic choices.
- Retain the reconstruction disclosure when publishing. Suggested wording is "An illustrated timeline of London. Geography, architecture, people and disaster scenes are simplified reconstructions."
V8 retained. Member requested visible pedestrians, busy roads, a populated Frost Fair, more event time and restrained zoom. Added animated figures, carts, buses, cars, stalls and a football group. 140 seconds at 24 fps. Real seconds map via newclock and oldclock into the original construction timeline. Bridge fire 61�68, Great Fire 71�79, frost fair 88�102, Blitz 119�125 seconds. Camera pulls back for construction and tilts over the bridge. Activity is stylised with simulated gait and illustrative crowd spacing. The football scene is symbolic. Historical reference https://www.londonmuseum.org.uk/collections/v/object-96982/view-of-a-frost-fair-on-the-thames-in-1684/ . No change to master skill. Render on Windows with NumPy, Pillow, Media Foundation and OpenGL. Run python -X utf8 river.py check for 20 frames, omit check to render in a fresh directory.
Early timber https://www.londonmuseum.org.uk/collections/v/object-420706/building-timber/
Roman period https://www.londonmuseum.org.uk/collections/london-stories/timeline-roman-london-londinium/
Early fire https://www.londonmuseum.org.uk/collections/london-stories/london-catastrophic-fires/
886 https://www.londonmuseum.org.uk/collections/london-stories/vikings/
1078 https://www.hrp.org.uk/tower-of-london/history-and-stories/the-white-tower/
Bridge and fires https://oldlondonbridge.com/2000-years-of-london-bridge/
1348 https://www.londonmuseum.org.uk/collections/london-stories/great-pestilence-london/
1665 https://www.londonmuseum.org.uk/collections/london-stories/the-great-plague-of-1665/
Rebuilding https://www.londonmuseum.org.uk/collections/v/object-486220/his-majesties-declaration-to-his-city-of-london-upon-occasion-of-the-late-calamity-by-the-lamentable-fire/
1684 https://www.londonmuseum.org.uk/collections/v/object-102145/a-frost-fair-on-the-thames-at-temple-stairs/
Palace https://www.parliament.uk/about/living-heritage/building/palace/architecture/key-dates-fire1834-to-present/
1863 https://library.ltmuseum.co.uk/portal/Default/en-GB/RecordView/Index/97
1940 https://www.londonmuseum.org.uk/docklands/free-galleries/docklands-at-war/

For a second delivery version, run python v11/smooth.py after the standard render and sound pass. It estimates intermediate motion between the 12 native frames per second, then draws the 24 fps titles. Fast-moving details and edges can show interpolation artefacts. Use the cinema preset to avoid frame estimation.
