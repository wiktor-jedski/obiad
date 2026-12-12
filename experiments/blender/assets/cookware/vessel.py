"""Rounded rectangular profiles for shallow platters, dishes and lids."""
from math import cos, pi, sin

from core.primitives import mesh


def vessel(name, profile, color, owner):
    """Sweep rounded rectangles through a section (half width, half depth, radius, z)."""
    verts, faces = [], []
    n = 40
    for w,d,r,z in profile:
        offset = len(verts)
        for j,(sx,sy) in enumerate([(1,1),(-1,1),(-1,-1),(1,-1)]):
            for k in range(n//4):
                a = (j+k/(n//4-1))*pi/2
                verts.append((sx*(w-r)+r*cos(a), sy*(d-r)+r*sin(a), z))
        if offset:
            for j in range(n):
                a,b = offset+j,offset+(j+1)%n
                faces.append((a-n,b-n,b,a))
    faces.extend((range(n), range(len(verts)-n, len(verts))))
    return mesh(name,verts,faces,color,parent=owner,smooth=True)
