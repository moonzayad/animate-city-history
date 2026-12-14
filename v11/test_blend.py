import bpy as b
s=b.context.scene
s.render.engine='CYCLES';s.cycles.samples=2;s.cycles.use_denoising=True
s.render.resolution_percentage=33
s.render.image_settings.file_format='JPEG'
print(b.data.volumes[0].filepath,flush=True)
for f in [1520,1790,2209,3040]:
 s.frame_set(f)
 print(f,len(list(b.context.evaluated_depsgraph_get().object_instances)),flush=True)
 s.render.filepath='//sample'+str(f)+'.jpg'
 b.ops.render.render(write_still=True)
