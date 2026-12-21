Animated Data Engineering Icon Builder

This script downloads official Simple Icons SVG marks and creates subtle pulsing-glow GIFs.

Requirements (Python 3.9+):
  py -m pip install requests cairosvg pillow

Run from the root of your KanikaG13 repository:
  py create_animated_icons.py

It creates assets/animated/*.gif and animated-data-engineering-icons.zip.
Then upload the 15 GIF files from assets/animated into the GitHub repository's
assets/animated folder. The README paths should then resolve.

Internet access is required to download the official SVG marks.
