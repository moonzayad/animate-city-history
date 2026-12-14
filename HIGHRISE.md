# Tall structures and construction machinery

Visual reference reviewed at https://www.tiktok.com/@historical3d/video/7712644535498657054 (Burj Khalifa). Creative direction only. Check engineering claims and dates independently.

- Near 4 and 12 seconds the pit and foundation pattern are legible from above. Establish the surrounding streets and site access before moving in.
- Near 16 and 22 seconds the viewpoint follows the active deck, mast and lifting equipment. Keep the hook, cable and load connected. Show the core ahead of the envelope.
- Around 27–32 seconds pull back to compare the changing silhouette to nearby buildings. Keep exposed structure distinct from installed panels.
- Around 37–48 seconds track the upper work and show the equipment leaving. Finish wide. Never infer exact floor dates or heights by linearly interpolating milestones.

For a large building prompt determine the construction system and period first. Use appropriate equipment where documented. Research period scaffolds, animal transport, lifting devices and hand labour for older sites. Modern excavators and tower cranes do not belong in ancient or medieval scenes. For a named skyscraper verify the plan, setbacks, construction sequence, crane locations, handover and any numerical labels. Use a full-height view and a work-deck view. Review the access path for machinery, overlap with slabs, lifting clearance and disappearance of workers. Preserve Aiden and phrase timing.

![Rendered construction stages](docs/highrise.png)

## Standalone modern demonstration

On Windows with desktop OpenGL 3.3, Python dependencies, FFmpeg, FFprobe and the local Qwen 0.6B CustomVoice checkpoint run

~~~powershell
python highrise.py --levels 24 --height 24 --width 720 --out out/tower
~~~

Or pass --voice-dir clips with line0.wav through line2.wav matching the three phrases in highrise.study. The clip lasts 16 seconds. The height parameter is in abstract scene units. The camera follows the working floor, shows a wider comparison and finishes with a pullback. The demonstration includes a tracked excavator, moving truck, foundation elements, floor structure, lattice mast and rotating jib, hoist, curtain wall, synthesized ambience and captions.

This is a stylized engineering illustration with compressed timing. It does not reproduce Dubai or any particular site. The fleet and access routes are simplified. The crane is removed as a stage change. Do not claim simulated engineering loads, actual site logistics or a verified dismantling sequence. This example is a separate renderer. For new historical films adapt the geometry and timeline from evidence before use.
The site starts on bare ground. Roads appear progressively and surrounding plots follow staggered schedules for foundations, floors and glazing. The continuous camera moves from a site overview to an overhead foundation view, tracks the working deck and widens to reveal the district.

The inset is a live, local site plan. Gold marks the lot, the white dot shows the camera and the turquoise wedge indicates the viewing direction. The surrounding blocks appear as each plot starts construction. This fictional plan is unsuitable as a geographic reference. Traffic, landscaping, glazing and sidewalks are modern study assets only.
