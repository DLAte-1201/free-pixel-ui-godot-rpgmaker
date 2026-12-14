PIXEL STREAM OVERLAYS  /  OBS Studio

Extract the ZIP to a permanent folder. Open preview.png to choose a look.
In OBS Studio, use a 1920 x 1080 base canvas (Settings > Video). For 720p
streams you can keep this canvas and set the output to 1280 x 720.

Select a scene. In Sources click +, choose Image, create a new source,
then Browse to a PNG and click OK. Keep screens at X 0, Y 0 at original
size. For a custom title choose starting.png and add a Text source above
it. Center the text at (960, 556) within a 1320 x 176 area. Files ending
in -en have the English text baked in. Use one version at a time.

CAMERA
Add a Video Capture Device source and place its Image frame above it
in Sources. Right-click each source > Transform > Edit Transform. Use
top-left alignment and original frame size. Positions below are relative
to the top-left of the PNG. Crop the camera to match before sizing it.

webcam-16x9.png   688 x 408   opening 640 x 360 at (24, 24)
Example: frame at (40, 40), camera at (64, 64). Lock both when aligned.
