"""Bound pork with green onion, soy and mustard."""

from assets.ingredients.pierogi import spoonful
from core.materials import mat

PORK = '#bf644a'


def season(portion):
    portion.name = 'Pork filling'
    for i, color in enumerate((PORK, '#609331', '#f7be69', '#55301d')):
        portion.data.materials[i] = mat(color)
    return portion


def filled_centre():
    return season(spoonful())
