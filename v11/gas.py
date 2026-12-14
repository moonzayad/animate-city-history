import bpy as b
from pathlib import Path
root=Path(__file__).resolve().parent
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene;s.frame_end=72;s.render.fps=24
b.ops.mesh.primitive_cube_add(location=(0,0,3.5))
d=b.context.object;d.dimensions=(5,5,8);b.ops.object.transform_apply(location=False,rotation=False,scale=True)
m=d.modifiers.new('Gas','FLUID');m.fluid_type='DOMAIN';b.context.view_layer.update()
q=m.domain_settings;q.domain_type='GAS';q.resolution_max=56;q.cache_type='ALL';q.cache_frame_end=72
q.cache_directory=str(root/'gas');q.cache_data_format='OPENVDB';q.use_noise=False;q.vorticity=1.35;q.time_scale=1.27;q.burning_rate=.82
b.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=.57,location=(0,0,.46))
o=b.context.object;m=o.modifiers.new('Flame','FLUID');m.fluid_type='FLOW';b.context.view_layer.update()
p=m.flow_settings;p.flow_type='BOTH';p.flow_behavior='INFLOW';p.fuel_amount=.97;p.use_initial_velocity=True;p.velocity_coord=(.42,.25,1.32);p.smoke_color=(.15,.12,.1)
o.hide_render=True;b.ops.object.select_all(action='DESELECT');d.select_set(True);b.context.view_layer.objects.active=d
b.ops.wm.save_as_mainfile(filepath=str(root/'GasSource.blend'))
print(b.ops.fluid.bake_all(),flush=True)

