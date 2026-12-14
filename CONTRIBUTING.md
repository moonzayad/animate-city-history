# Working on History3D

Use Python 3.12 and install requirements.txt. Make small changes on a branch. Keep renders, credentials and private sources outside the repository. Run these from the project root.

~~~sh
python -m unittest discover -s tests -v
python test_universal.py
python test_production.py
python test_scenic.py
python test_voice.py
python v11/pipeline.py check
~~~

For rendering changes, record OS, GPU, renderer, frame count, dimensions, excerpt duration and whether audio was reviewed. Show at least an opening, midpoint and ending frame. Compare year captions with the narration and inspect all seams. The scripted checks cannot establish historical authenticity or grant publication rights.

For historical corrections, give an institution, URL, dated page or object number, the supported claim, and a note on uncertainty. Do not include copyrighted scans or recordings without redistribution rights. Consult NOTICE.md before contributing assets.
