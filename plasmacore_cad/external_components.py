from .common import box
import cadquery as cq

def build(cfg):
    a = cfg["assumptions"]["external_components"]
    return {
        "rf_matching_network": box(a["rf_matching_box"], (320, 0, 230)),
        "rf_generator_13_56MHz": box(a["rf_generator_box"], (510, 0, 230)),
        "dc_bias_2kV_supply": box(a["dc_bias_supply_box"], (500, 250, 230)),
        "rotary_pump": box(a["rotary_pump_box"], (0, -470, 80)),
        "pirani_gauge_envelope": box(a["pirani_gauge_box"], (360, 340, 160)),
        "penning_gauge_envelope": box(a["penning_gauge_box"], (430, 340, 160)),
        "cold_cathode_gauge_envelope": box(a["cold_cathode_gauge_box"], (500, 340, 160)),
        "gauge_controller": box(a["gauge_controller_box"], (400, 470, 180)),
        "mass_flow_controller": box(a["mfc_box"], (-400, 250, 230)),
        "residual_gas_analyser": box(a["rga_box"], (-400, -250, 230)),
        "turbo_pump": cq.Workplane("XY").workplane(offset=-210)
            .circle(a["turbo_pump_diameter_mm"]/2).extrude(a["turbo_pump_length_mm"])
    }
