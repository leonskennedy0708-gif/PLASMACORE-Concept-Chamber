import cadquery as cq
def build(cfg):
    p,a=cfg["paper_inputs"],cfg["assumptions"]
    ri=p["chamber_inner_diameter_mm"]/2; ro=ri+a["shell_wall_mm"]; h=p["chamber_height_mm"]
    shell=cq.Workplane("XY").circle(ro).circle(ri).extrude(h)
    fr=a["flange_outer_diameter_mm"]/2; t=a["flange_thickness_mm"]
    rb=a["flange_bolt_circle_diameter_mm"]/2; hr=a["flange_bolt_hole_diameter_mm"]/2
    n=a["flange_bolt_count"]
    import math
    pts=[(rb*math.cos(2*math.pi*i/n),rb*math.sin(2*math.pi*i/n)) for i in range(n)]
    def flange(z):
        f=cq.Workplane("XY").workplane(offset=z).circle(fr).circle(ro).extrude(t)
        holes=cq.Workplane("XY").workplane(offset=z-1).pushPoints(pts).circle(hr).extrude(t+2)
        return f.cut(holes)
    return {"shell":shell,"bottom_flange":flange(-t),"top_flange":flange(h),
            "bottom_closure":cq.Workplane("XY").workplane(offset=-t-8).circle(ri).extrude(8),
            "top_closure":cq.Workplane("XY").workplane(offset=h+t).circle(ri).extrude(8)}
