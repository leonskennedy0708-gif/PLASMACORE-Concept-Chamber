import math
import cadquery as cq

def radial_plane(angle_deg, radius, z):
    a=math.radians(angle_deg)
    return cq.Plane(origin=(radius*math.cos(a),radius*math.sin(a),z),
                    xDir=(-math.sin(a),math.cos(a),0),
                    normal=(math.cos(a),math.sin(a),0))

def radial_cyl(r,length,angle,r0,z):
    return cq.Workplane(radial_plane(angle,r0,z)).circle(r).extrude(length)

def box(size,center):
    return cq.Workplane("XY").box(*size).translate(center)
