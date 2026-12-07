# SPDX-FileCopyrightText: 2026 Nilton León
# SPDX-License-Identifier: MIT
# Texto de la licencia: ../LICENSE-MIT.txt
"""Genera una escena original y editable. Ejecutar con Blender en segundo plano."""
import math
import sys
from pathlib import Path

import bpy
from mathutils import Vector

args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
out = Path(args[0] if args else ".").resolve()
out.mkdir(parents=True, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene


def material(name, color, metallic=0.0, roughness=0.4):
    m = bpy.data.materials.new(name)
    m.diffuse_color = (*color, 1.0)
    m.use_nodes = True
    p = m.node_tree.nodes.get("Principled BSDF")
    p.inputs["Base Color"].default_value = (*color, 1.0)
    p.inputs["Metallic"].default_value = metallic
    p.inputs["Roughness"].default_value = roughness
    return m


def finish(obj, name, mat, bevel=0):
    obj.name = name
    obj.data.materials.append(mat)
    if bevel:
        b = obj.modifiers.new("Bordes suaves", "BEVEL")
        b.width, b.segments = bevel, 4
        obj.modifiers.new("Normales", "WEIGHTED_NORMAL")
    return obj


def cube(name, loc, dims, mat, bevel):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    obj = bpy.context.object
    obj.dimensions = dims
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    return finish(obj, name, mat, bevel)


def cylinder(name, loc, radius, depth, mat, bevel, rotation=(0, 0, 0)):
    bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=radius, depth=depth, location=loc, rotation=rotation)
    obj = finish(bpy.context.object, name, mat, bevel)
    for polygon in obj.data.polygons:
        polygon.use_smooth = len(polygon.vertices) == 4
    return obj


mint = material("Cerámica turquesa", (0.025, 0.54, 0.39), 0.11, 0.25)
gold = material("Metal ámbar", (0.93, 0.31, 0.045), 0.21, 0.29)
dark = material("Azul noche", (0.018, 0.037, 0.077))
stage = material("Pedestal lavanda", (0.095, 0.075, 0.21), 0.17, 0.33)
cube("Cubo", (0, 0, 1.30), (1.72, 1.72, 1.72), mint, 0.19)
cylinder("Pedestal", (0, 0, 0.22), 1.42, 0.44, stage, 0.075)
cylinder("Botón superior", (0, 0, 2.23), 0.38, 0.24, gold, 0.065)
front = (math.pi / 2, 0, 0)
cylinder("Disco frontal", (-0.13, -0.89, 1.39), 0.46, 0.09, dark, 0.021, front)
cylinder("Punto del disco", (-0.13, -0.95, 1.39), 0.19, 0.05, gold, 0.018, front)
for z in (1.04, 1.28, 1.52, 1.76):
    cube("Detalle lateral", (0.875, 0.1, z), (0.075, 0.64, 0.10), dark, 0.035)
bpy.ops.mesh.primitive_plane_add(size=200)
finish(bpy.context.object, "Fondo", dark)


def aim(obj, xyz):
    obj.rotation_euler = (Vector(xyz) - obj.location).to_track_quat("-Z", "Y").to_euler()


def light(name, pos, power, size, color):
    data = bpy.data.lights.new(name, type="AREA")
    data.energy, data.shape, data.size, data.color = power, "DISK", size, color
    obj = bpy.data.objects.new(name, data)
    scene.collection.objects.link(obj)
    obj.location = pos
    aim(obj, (0, 0, 1.1))


light("01 Principal suave", (-3.8, -4.8, 6.5), 680, 3.6, (1.0, 0.88, 0.75))
light("02 Relleno frío", (4.0, -1.0, 4.0), 450, 4.0, (0.64, 0.80, 1.0))
light("03 Contraluz", (1.0, 3.5, 5.1), 830, 2.7, (0.84, 0.57, 1.0))

orbit = bpy.data.objects.new("Órbita de cámara", None)
scene.collection.objects.link(orbit)
orbit.location = (0, 0, 1.22)
data = bpy.data.cameras.new("Cámara vertical")
camera = bpy.data.objects.new("Cámara vertical", data)
scene.collection.objects.link(camera)
camera.parent = orbit
camera.location = (-2.25, -6.1, 3.0)
camera.rotation_euler = (-camera.location).to_track_quat("-Z", "Y").to_euler()
data.lens = 40
scene.camera = camera
for fr, angle in ((1, 0), (240, 80)):
    orbit.rotation_euler.z = math.radians(angle)
    orbit.keyframe_insert(data_path="rotation_euler", index=2, frame=fr)
for curve in orbit.animation_data.action.fcurves:
    for p in curve.keyframe_points:
        p.interpolation = "BEZIER"
        p.handle_left_type = p.handle_right_type = "AUTO_CLAMPED"

world = bpy.data.worlds.new("Ambiente")
world.use_nodes = True
world.node_tree.nodes.get("Background").inputs[0].default_value = (0.27, 0.34, 0.52, 1.0)
world.node_tree.nodes.get("Background").inputs[1].default_value = 0.29
scene.world = world
scene.render.engine = "CYCLES"
scene.cycles.device = "CPU"
scene.cycles.samples = 12
scene.cycles.use_denoising = False
scene.cycles.max_bounces = 4
scene.render.fps = 30
scene.frame_start, scene.frame_end = 1, 240
scene.render.resolution_x, scene.render.resolution_y = 540, 960
scene.render.resolution_percentage = 50
scene.render.image_settings.file_format = "PNG"
scene.render.filepath = "//frames/"
scene.frame_set(100)
bpy.ops.wm.save_as_mainfile(filepath=str(out / "orbita-3d.blend"), compress=True)
