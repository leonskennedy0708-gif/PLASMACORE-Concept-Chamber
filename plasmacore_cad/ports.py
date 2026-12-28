import math, cadquery as cq
from .common import radial_plane,radial_cyl
def build(cfg,measurement_z):
    a=cfg["assumptions"]; ri=cfg["paper_inputs"]["chamber_inner_diameter_mm"]/2
    parts={}; cutters=[]
    for item in a["port_layout"]:
        name,size=item["name"],item["size"]; ang=item["angle_deg"]
        z=measurement_z if item.get("z_role")=="chip" else item["z_mm"]
        bore=a["port_bore_diameter_mm"][size]/2
        tube=radial_cyl(a["port_tube_outer_diameter_mm"][size]/2,a["port_tube_lengths_mm"][size],ang,ri-1,z)
        cutter=radial_cyl(bore,a["port_tube_lengths_mm"][size]+a["shell_wall_mm"]+4,ang,ri-2,z)
        rfl=a["cf_flange_outer_diameter_mm"][size]/2; tf=a["cf_flange_thickness_mm"][size]
        plane=radial_plane(ang,ri+a["port_tube_lengths_mm"][size]-1,z)
        f=cq.Workplane(plane).circle(rfl).circle(bore).extrude(tf)
        rb=a["cf_bolt_circle_diameter_mm"][size]/2; hr=a["cf_bolt_hole_diameter_mm"][size]/2
        n=a["cf_bolt_count"][size]
        pts=[(rb*math.cos(2*math.pi*i/n),rb*math.sin(2*math.pi*i/n)) for i in range(n)]
        f=f.cut(cq.Workplane(plane).pushPoints(pts).circle(hr).extrude(tf))
        parts[name]={"tube":tube,"flange":f}
        if "viewport" in name:
            glass = radial_cyl(
                a["viewport_window_diameter_mm"]/2,
                a["viewport_window_thickness_mm"],
                ang, ri + a["port_tube_lengths_mm"][size] - 1, z
            )
            parts[name]["viewport_window"] = glass
        cutters.append(cutter)
    return parts,cutters
