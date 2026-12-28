import pyvista as pv
def show(path):
    mesh=pv.read(str(path)); pl=pv.Plotter()
    def full():
        pl.clear(); pl.add_mesh(mesh,color="lightsteelblue",show_edges=True); pl.add_axes(); pl.view_isometric(); pl.render()
    def section():
        pl.clear(); pl.add_mesh(mesh.clip(normal="x",origin=(0,0,0)),color="lightsteelblue",show_edges=True); pl.add_axes(); pl.view_isometric(); pl.render()
    def exploded():
        pl.clear(); pl.add_mesh(mesh,color="lightsteelblue",opacity=.45); shifted=mesh.copy(); shifted.translate((0,0,35),inplace=True); pl.add_mesh(shifted,color="orange",opacity=.35); pl.add_axes(); pl.view_isometric(); pl.render()
    full(); pl.add_text("1 full | 2 section | 3 exploded | q quit",font_size=10)
    pl.add_key_event("1",full); pl.add_key_event("2",section); pl.add_key_event("3",exploded); pl.show()
