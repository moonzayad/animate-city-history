"""Blender smoke checks specific to examples/demo.json."""
import bpy, math
sc=bpy.context.scene
building=bpy.data.objects['Geometry test']
rig=next(o for o in sc.objects if o.type=='ARMATURE')
assert len(rig.pose.bones)==11
assert any(n.type=='EXTRUDE_MESH' for n in building.modifiers[0].node_group.nodes)
assert abs(building.dimensions.z-4)<.001
assert all(any(n.type=='BSDF_PRINCIPLED' for n in bpy.data.materials[k].node_tree.nodes) for k in ['wood','steel','glass','brick','stone'])
zs=[]
contacts={}
for frame in range(1,sc.frame_end+1):
    sc.frame_set(frame)
    zs.append(bpy.data.objects['Gravity test'].matrix_world.translation.z)
    for side in [-1,1]:
        x=rig.pose.bones['Boot'+str(side)].head
        assert x.z>=.084
        if abs(x.z-.085)<.0001:
            if contacts.get(side) and contacts[side][0]==frame-1:
                assert abs(contacts[side][1]-x.x)<.001
            contacts[side]=(frame,x.x)
assert len(contacts)==2
assert zs[0]>2 and .15<zs[-1]<.4, (zs[0],zs[-1])
print('PASS: 11 bones, planted feet, geometry extrusion, materials, rigid body',zs[0],zs[-1])
