"""Synthetic walking and rigid-body benchmark. Units are metres."""
import bpy, math
from mathutils import Vector, Matrix

def add_demo(sc,ground,cube):
    def paint(name,color):
        m=bpy.data.materials.new(name)
        m.use_nodes=True
        m.node_tree.nodes.get('Principled BSDF').inputs['Base Color'].default_value=(*color,1)
        return m
    navy=paint('Indigo',(.025,.063,.11))
    red=paint('Ochre',(.68,.135,.037))
    skin=paint('Skin',(.62,.29,.135))
    dark=paint('Leather',(.041,.02,.011))
    gold=paint('Gold',(.98,.55,.11))
    def ball(name,loc,size,mat):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=16,ring_count=10,location=loc)
        o=bpy.context.object
        o.name=name
        o.scale=size
        o.data.materials.append(mat)
        for p in o.data.polygons:p.use_smooth=True
        return o
    def limbs(t):
        step=t*2.0
        x=-1.65+.62*step
        hip=.974+.016*math.cos(2*math.pi*step)
        pts={}
        def link(name,a,b):pts[name]=(Vector(a),Vector(b))
        link('Body',(x,0,hip-.085),(x+.032,0,hip+.56))
        for sign in [-1,1]:
            f=(step*.5+.25*sign)%1
            swing=max(0,(f-.5)*2)
            dx=.31-1.24*f+1.24*swing*swing*(3-2*swing)
            ankle=Vector((x+dx,sign*.102,.113+.164*math.sin(math.pi*swing)))
            pelvis=Vector((x,sign*.102,hip))
            d=ankle-pelvis
            knee=(ankle+pelvis)/2+Vector((-d.z,0,d.x)).normalized()*math.sqrt(max(0,.452**2-d.length_squared/4))
            link('Thigh'+str(sign),pelvis,knee)
            link('Shin'+str(sign),knee,ankle)
            link('Boot'+str(sign),ankle+Vector((-.072,0,-.028)),ankle+Vector((.17,0,-.028)))
            shoulder=Vector((x+.032,sign*.21,hip+.467))
            a=-dx*1.68-.2
            elbow=shoulder+Vector((.294*math.sin(a),0,-.294*math.cos(a)))
            wrist=elbow+Vector((.275*math.sin(a+.53),0,-.275*math.cos(a+.53)))
            link('Sleeve'+str(sign),shoulder,elbow)
            link('Cuff'+str(sign),elbow,wrist)
        return pts
    rest=limbs(0)
    bpy.ops.object.armature_add(enter_editmode=True)
    rig=bpy.context.object
    bones=rig.data.edit_bones
    bones.remove(bones[0])
    for name,(a,b) in rest.items():
        bone=bones.new(name)
        bone.head=a
        bone.tail=b
    bpy.ops.object.mode_set(mode='OBJECT')
    def attach(obj,name,offset):
        obj.parent=rig
        obj.parent_type='BONE'
        obj.parent_bone=name
        obj.location=offset
    for name,(a,b) in rest.items():
        width=.086 if name.startswith('Thigh') else .068
        size=(width,(b-a).length*.6,width)
        mat=navy
        if name=='Body':size=(.216,.391,.159);mat=red
        if name.startswith(('Sleeve','Cuff')):mat=red
        if name.startswith('Boot'):mat=dark;size=(.069,.15,.062)
        attach(ball(name,(0,0,0),size,mat),name,(0,-(b-a).length*.5,0))
        if name.startswith('Cuff'):attach(ball('Hand',(0,0,0),(.057,.081,.059),skin),name,(0,.025,0))
    for name,y,size,mat in [('Head',.109,(.129,.173,.132),skin),('Cap',.221,(.151,.089,.151),navy),('Scarf',-.018,(.161,.067,.152),gold)]:
        attach(ball(name,(0,0,0),size,mat),'Body',(0,y,0))
    for frame in range(1,sc.frame_end+1):
        for name,(a,b) in limbs((frame-1)/sc.render.fps).items():
            bone=rig.pose.bones[name]
            bone.matrix=Matrix.Translation(a) @ (b-a).to_track_quat('Y','Z').to_matrix().to_4x4()
            for prop in ['location','rotation_quaternion']:bone.keyframe_insert(data_path=prop,frame=frame)
    for obj,kind in [(ground,'PASSIVE'),(cube('Gravity test',(2.05,-.3,2.65),(.45,.45,.45),'brick'),'ACTIVE')]:
        bpy.ops.object.select_all(action='DESELECT')
        obj.select_set(True)
        bpy.context.view_layer.objects.active=obj
        bpy.ops.rigidbody.object_add()
        obj.rigid_body.type=kind
    sc.rigidbody_world.point_cache.frame_end=sc.frame_end
    for i in range(-12,13):
        cube('Kerb',(i,1.54,.085),(.977,.28,.17),'stone')
    for i in range(-4,1):
        for h in (1.4,3.05):
            cube('Frame',(i+.53,2.98,h),(.74,.12,1.08),'wood')
            cube('Pane',(i+.53,2.902,h),(.63,.05,.94),'glass')
            cube('Mullion',(i+.53,2.845,h),(.045,.05,.95),'steel')
            cube('Sill',(i+.53,2.878,h-.52),(.81,.34,.11),'stone')
    cam=sc.camera
    cam.animation_data_clear()
    for frame,x in [(1,-.96),(sc.frame_end,.96)]:
        cam.location=(x+2.1,-7.8,2.88)
        cam.rotation_euler=(Vector((x,0,1.08))-cam.location).to_track_quat('-Z','Y').to_euler()
        for prop in ('location','rotation_euler'):cam.keyframe_insert(data_path=prop,frame=frame)
    cam.data.lens=49



