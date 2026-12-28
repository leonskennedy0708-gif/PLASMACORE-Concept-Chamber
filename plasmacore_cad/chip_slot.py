import cadquery as cq
from .common import radial_plane,radial_cyl
def build(cfg,z):
    a=cfg["assumptions"]; c=a["chip"]; ri=cfg["paper_inputs"]["chamber_inner_diameter_mm"]/2
    # Port axis is +X; carrier is a removable cassette with a keyed rail and clip.
    plane=radial_plane(0,c["chip_face_radius_from_axis_mm"],z)
    carrier=cq.Workplane(plane).rect(c["carrier_width_mm"],c["carrier_length_mm"]).extrude(c["carrier_thickness_mm"])
    chipplane=radial_plane(0,c["chip_face_radius_from_axis_mm"]+0.2,z)
    chip=cq.Workplane(chipplane).rect(c["width_mm"],c["length_mm"]).extrude(c["thickness_mm"])
    key=cq.Workplane(plane).center(0,-c["carrier_length_mm"]/2+3).rect(c["key_width_mm"],8).extrude(2)
    clip=cq.Workplane(plane).center(0,c["carrier_length_mm"]/2-2).rect(c["carrier_width_mm"],c["retaining_clip_thickness_mm"]).extrude(2)
    window=radial_cyl(c["protective_window_diameter_mm"]/2,c["protective_window_thickness_mm"],0,c["chip_face_radius_from_axis_mm"]-3,z)
    shutter=radial_cyl(c["protective_window_diameter_mm"]/2+3,c["shutter_thickness_mm"],0,c["chip_face_radius_from_axis_mm"]-7,z)
    arm=radial_cyl(c["arm_outer_diameter_mm"]/2,ri-c["chip_face_radius_from_axis_mm"]+20,0,c["chip_face_radius_from_axis_mm"],z)
    arm=arm.cut(radial_cyl(c["arm_inner_diameter_mm"]/2,ri-c["chip_face_radius_from_axis_mm"]+22,0,c["chip_face_radius_from_axis_mm"]-1,z))
    feed={}
    for i,name in enumerate(c["feedthrough_names"]):
        feed["sma_"+name]=radial_cyl(6,28,0,ri+45,z+(i-1)*13)
    return {"alumina_chip":chip,"keyed_carrier":carrier,"carrier_key":key,
            "retaining_clip":clip,"replaceable_protective_window":window,
            "tungsten_deposition_shutter":shutter,"retractable_arm":arm,**feed}
