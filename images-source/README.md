# Source images

Full-size originals for making smaller copies. Hugo doesn't publish this folder; never copy an original into `static/`, which it does publish.

`professional_headshot_original.jpeg` is the 3437 px portrait, its camera metadata stripped losslessly with `jpegtran -copy none`. From the repo root, this recreates the homepage's 900 px copy byte for byte:

```bash
uv run --no-project --with pillow python -I -c "
from PIL import Image
Image.open('images-source/professional_headshot_original.jpeg').convert('RGB').resize((900, 900), Image.LANCZOS).save('static/images/professional_headshot_small.jpeg', quality=82, optimize=True, progressive=True)
"
```

The build stops if the homepage portrait is wider than 900 px.
