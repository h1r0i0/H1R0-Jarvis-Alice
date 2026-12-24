"""Optional Pillow capture; no disk writes or background polling."""
def capture_png(confirmed=False):
    if confirmed is not True:
        raise PermissionError("Screen capture requires confirmation")
    from io import BytesIO
    from PIL import ImageGrab
    with ImageGrab.grab() as image:
        image.thumbnail((1280, 720))
        with BytesIO() as buffer:
            image.save(buffer, format="PNG")
            return buffer.getvalue()
