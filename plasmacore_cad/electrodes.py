import cadquery as cq
def build(cfg):
    p,a=cfg["paper_inputs"],cfg["assumptions"]; r=a["electrode_diameter_mm"]/2
    t=a["electrode_thickness_mm"]; z=a["bottom_electrode_bottom_z_mm"]; gap=p["electrode_gap_mm"]
    bottom=cq.Workplane("XY").workplane(offset=z).circle(r).extrude(t)
    graphite=cq.Workplane("XY").workplane(offset=z+t).circle(a["graphite_tile_diameter_mm"]/2).extrude(a["graphite_tile_thickness_mm"])
    topz=z+t+a["graphite_tile_thickness_mm"]+gap
    top=cq.Workplane("XY").workplane(offset=topz).circle(r).extrude(t)
    # Gap is the clear distance from graphite tile top to top anode lower face.
    return {"bottom_cathode_target":bottom,"graphite_tile":graphite,"top_anode":top,
            "measurement_z":z+t+a["graphite_tile_thickness_mm"]+p["measurement_plane_above_bottom_electrode_mm"],
            "clear_gap":gap}
