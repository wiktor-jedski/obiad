"""Compare rendered frames directly with approved PNGs, not lossy video encodes."""

import json

import numpy as np
from PIL import Image


def compare(folder, baseline, frames):
    """Record normalized pixel RMSE. Allow for small OptiX denoising differences."""
    errors = {}
    for frame in frames:
        image = f'{frame:04}.png'
        with Image.open(folder / image) as current, Image.open(baseline / folder.name / image) as reference:
            if current.size != reference.size:
                raise ValueError(f'{folder.name}/{image}: dimensions changed')
            delta = np.asarray(current.convert('RGB'), dtype=np.float32) - np.asarray(reference.convert('RGB'))
            errors[frame] = float(np.sqrt(np.mean(delta**2)) / 255)
    (folder / 'regression.json').write_text(json.dumps(errors, indent=2))
    print(folder.name, 'max RMSE:', max(errors.values()), flush=True)
    return [f'{folder.name}/{f}' for f, err in errors.items() if err > .005]
