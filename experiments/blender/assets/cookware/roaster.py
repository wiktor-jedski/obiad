"""Copper enamel dish and its removable domed cover."""
from assets.cookware.vessel import vessel
from core.materials import mat
from core.palette import INK, VANILLA
from core.primitives import box, cyl, group, lathe

SEAT = 9.65
COPPER = '#b54425'


def roaster():
    dish = group('Roaster')
    vessel('Enamel dish', [(12.2,7.25,2.2,0),(12.8,7.85,2.8,0),(13.32,8.37,3.32,.42),
           (13.55,8.6,3.55,1.2),(14.26,9.31,4.26,9),(14.36,9.41,4.36,SEAT),
           (13.56,8.61,3.56,SEAT),(12.88,7.93,2.88,1.6),(12.5,7.55,2.5,.85),
           (12.07,7.12,2.07,.65),(11.77,6.82,1.77,.65)], COPPER,dish)
    for s in (-1,1):
        box('Lug',(s*15.25,0,8.85),(4.5,6.8,1.15),COPPER,.53,dish)
        box('Thumb rest',(s*15.84,0,9.4),(2.83,5.23,.18),'#d76838',.08,dish)
    return dish


def lid(dish):
    lid = group('Lid',parent=dish)
    lid['body'] = 'Lid'
    cover = vessel('Domed cover',[(14.23,9.28,4.23,0),(14.46,9.51,4.46,.21),
           (14.46,9.51,4.46,.49),(14.18,9.23,4.18,.78),(13.73,8.78,3.73,.79),
           (13.46,8.51,3.46,1.22),(12.6,7.65,3.1,1.67),(11,6.05,2.6,2.06),
           (8.5,3.55,1.8,2.27),(7.5,2.55,1.1,2.29)],'#d9622b',lid)
    cover.data.materials.append(mat(VANILLA))
    for f in cover.data.polygons:
        if .2<f.center.z<.5:
            f.material_index = 1
    cyl('Knob base',(0,0,2.47),2.44,.45,VANILLA,.18,lid)
    lathe('Lid knob',[(0,2.62),(1.45,2.62),(1.17,3.16),(1.34,3.44),(2.24,3.83),
                      (2.31,4.27),(2.11,4.68),(1.86,4.76),(0,4.76)],INK,parent=lid)
    return lid
