"""Scrub the shell, pull its beard toward the hinge and test an open shell by tapping."""

from math import cos, hypot

from assets.cookware.strainer import strainer, wire_height
from assets.fixtures.faucet import faucet
from assets.ingredients.mussel import beard, mussel
from assets.utensils.scrub_brush import scrub_brush
from assets.utensils.spoons import tasting_spoon
from core.camera import camera
from core.materials import finish
from core.motion import ease, key
from core.timing import FRAMES
from effects.rinse_water import rinse_water


def clean_mussels(view):
    steel = finish('Satin stainless', '#bdd4da', .31, .44)
    _, lever = faucet(steel)
    for f, angle in ((1, .31), (11, .99), (69, .99), (80, .31)):
        key(lever, f, rot=(0, angle, 0))
    basket = strainer(steel)
    basket.rotation_euler.z = .85
    rinse_water(basket, lambda f: (0, 0, 0), surface=5.81)
    shell, _ = mussel()
    root = beard(shell)
    brush = scrub_brush()
    lower = next(child for child in shell.children if child.type == 'MESH')
    seat = max(wire_height(hypot(v.co.x, v.co.y))-v.co.z for v in lower.data.vertices)+.043
    for f in FRAMES:
        key(shell, f, (0, 0, 4.93-(4.93-seat)*ease(f, 67, 82)))
        pull = ease(f, 47, 60)
        key(root, f, (-.87-5.8*pull, -1.12-4.25*pull, 1.89*pull-29*ease(f, 61, 77)), (0, 0, -.54*pull))
        withdraw = 1-ease(f, 1, 12)+ease(f, 41, 54)
        key(brush, f, (1.84*cos(f*.61)+25*withdraw, -.77, 5.52+1.93*withdraw))
    reject, hinge = mussel(angle=.67)
    # Align the base of the spoon to the actual high point of the open upper valve.
    shell_top = hinge.children[0]
    crown = max((hinge.matrix_basis @ shell_top.matrix_basis @ v.co for v in shell_top.data.vertices),
                key=lambda v: v.z)
    spoon = tasting_spoon()
    for f in FRAMES:
        x = 9.18+18*(1-ease(f, 59, 76))
        key(reject, f, (x, -4.58, 3.74-22*ease(f, 96, 105)**2))
        tap = sum(ease(f, t-4, t)-ease(f, t, t+3) for t in (81, 89))
        key(spoon, f, (x+crown.x+18*ease(f, 92, 103), -4.58+crown.y, 3.74+crown.z+.84+2.01*(1-tap)))
    camera((3.83, 0, 4.64), 36, 27 if view == 'main' else 41)
