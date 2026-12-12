#!/usr/bin/env python3
"""Render six genuinely 3D Roblox-inspired cinematic scenes with Blender Eevee."""
from __future__ import annotations

import argparse
import math
import random
import shutil
import subprocess
import sys
from pathlib import Path

import bpy
from mathutils import Vector

ROOT = Path(__file__).resolve().parent
DURATIONS = (5, 6, 8, 11, 9, 6)
# Native production presets. The hosted GitHub runner uses "balanced" to keep
# software rendering practical; use "youtube" on a capable local GPU/CPU for
# native 1080x1920 output without upscaling.
QUALITY_PRESETS = {
    "youtube": {"width": 1080, "height": 1920, "fps": 30, "samples": 64, "crf": 17, "preset": "slow"},
    "balanced": {"width": 720, "height": 1280, "fps": 24, "samples": 32, "crf": 18, "preset": "medium"},
    "preview": {"width": 540, "height": 960, "fps": 15, "samples": 12, "crf": 22, "preset": "veryfast"},
}
FPS = QUALITY_PRESETS["youtube"]["fps"]
WIDTH, HEIGHT = QUALITY_PRESETS["youtube"]["width"], QUALITY_PRESETS["youtube"]["height"]
SAMPLES = QUALITY_PRESETS["youtube"]["samples"]
CRF = QUALITY_PRESETS["youtube"]["crf"]
ENCODE_PRESET = QUALITY_PRESETS["youtube"]["preset"]
TEXT = {
    "en": {
        "warning": "DON'T LOOK\nBEHIND YOU!",
        "room": "I'M IN YOUR ROOM.",
        "never": "I'VE NEVER\nLEFT YOU.",
        "friend": "NOW CHECK YOUR\nFRIEND'S PHONE.",
        "unknown": "UNKNOWN",
        "preview": "CAMERA PREVIEW",
        "time": "00:00",
    },
    "de": {
        "warning": "SIEH NICHT\nHINTER DICH!",
        "room": "ICH BIN IN DEINEM ZIMMER.",
        "never": "ICH HABE DICH\nNIE VERLASSEN.",
        "friend": "SCHAU JETZT AUF DAS HANDY\nDEINES FREUNDES.",
        "unknown": "UNBEKANNT",
        "preview": "KAMERAVORSCHAU",
        "time": "00:00",
    },
}


def mat(name, color, metallic=0.0, roughness=0.55, emission=None, strength=0.0):
    """Create a stylized cel-shaded material with a restrained edge rim.

    EEVEE's Shader to RGB converts diffuse lighting into a stepped three-band
    ramp. Emissive accents (phone glass, screen lettering and UNKNOWN's eyes)
    stay on a Principled shader so their glow remains controllable.
    """
    m = bpy.data.materials.new(name)
    m.diffuse_color = (*color, 1.0)
    m.use_nodes = True
    nodes = m.node_tree.nodes
    links = m.node_tree.links
    nodes.clear()
    output = nodes.new("ShaderNodeOutputMaterial")
    output.location = (760, 80)

    if emission:
        shader = nodes.new("ShaderNodeBsdfPrincipled")
        shader.location = (470, 80)
        shader.inputs["Base Color"].default_value = (*color, 1.0)
        shader.inputs["Metallic"].default_value = metallic
        shader.inputs["Roughness"].default_value = roughness
        emission_key = "Emission Color" if "Emission Color" in shader.inputs else "Emission"
        if emission_key in shader.inputs:
            shader.inputs[emission_key].default_value = (*emission, 1.0)
        if "Emission Strength" in shader.inputs:
            shader.inputs["Emission Strength"].default_value = strength
        links.new(shader.outputs["BSDF"], output.inputs["Surface"])
        return m

    diffuse = nodes.new("ShaderNodeBsdfDiffuse")
    diffuse.location = (-700, 100)
    diffuse.inputs["Color"].default_value = (*color, 1.0)
    diffuse.inputs["Roughness"].default_value = 1.0

    shader_to_rgb = nodes.new("ShaderNodeShaderToRGB")
    shader_to_rgb.location = (-470, 100)
    links.new(diffuse.outputs["BSDF"], shader_to_rgb.inputs["Shader"])

    bands = nodes.new("ShaderNodeValToRGB")
    bands.location = (-230, 100)
    bands.color_ramp.interpolation = "CONSTANT"
    elements = bands.color_ramp.elements
    elements[0].position = 0.0
    elements[0].color = (color[0] * 0.27, color[1] * 0.27, color[2] * 0.27, 1.0)
    elements[1].position = 0.72
    elements[1].color = (*color, 1.0)
    mid = elements.new(0.38)
    mid.color = (color[0] * 0.62, color[1] * 0.62, color[2] * 0.62, 1.0)
    links.new(shader_to_rgb.outputs["Color"], bands.inputs["Fac"])

    # Facing-based rim light creates a readable silhouette without flattening
    # the entire scene or making every object glow.
    layer = nodes.new("ShaderNodeLayerWeight")
    layer.location = (-450, -210)
    rim_ramp = nodes.new("ShaderNodeValToRGB")
    rim_ramp.location = (-220, -210)
    rim_ramp.color_ramp.elements[0].position = 0.06
    rim_ramp.color_ramp.elements[0].color = (1, 1, 1, 1)
    rim_ramp.color_ramp.elements[1].position = 0.24
    rim_ramp.color_ramp.elements[1].color = (0, 0, 0, 1)
    links.new(layer.outputs["Facing"], rim_ramp.inputs["Fac"])

    rim_mix = nodes.new("ShaderNodeMixRGB")
    rim_mix.location = (30, 90)
    rim_mix.blend_type = "MIX"
    rim_mix.inputs["Color2"].default_value = (
        min(1.0, color[0] * 1.45 + 0.10),
        min(1.0, color[1] * 1.45 + 0.15),
        min(1.0, color[2] * 1.45 + 0.22),
        1.0,
    )
    links.new(rim_ramp.outputs["Color"], rim_mix.inputs["Fac"])
    links.new(bands.outputs["Color"], rim_mix.inputs["Color1"])

    emission_shader = nodes.new("ShaderNodeEmission")
    emission_shader.location = (470, 80)
    links.new(rim_mix.outputs["Color"], emission_shader.inputs["Color"])
    links.new(emission_shader.outputs["Emission"], output.inputs["Surface"])
    return m


def cube(name, loc, scale, material, bevel=0.04, parent=None):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    o = bpy.context.object
    o.name = name
    o.dimensions = scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if material:
        o.data.materials.append(material)
    if bevel:
        mod = o.modifiers.new("Soft cinematic bevels", "BEVEL")
        mod.width = bevel
        mod.segments = 3
        o.modifiers.new("Weighted corner normals", "WEIGHTED_NORMAL")
    if parent:
        o.parent = parent
        o.location = loc
    return o


def sphere(name, loc, scale, material, parent=None):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=12, radius=1, location=loc)
    o = bpy.context.object
    o.name = name
    o.scale = scale
    if material:
        o.data.materials.append(material)
    bpy.ops.object.shade_smooth()
    if parent:
        o.parent = parent
        o.location = loc
    return o


def empty(name, loc=(0, 0, 0), parent=None):
    o = bpy.data.objects.new(name, None)
    bpy.context.collection.objects.link(o)
    o.empty_display_type = "PLAIN_AXES"
    o.location = loc
    if parent:
        o.parent = parent
        o.location = loc
    return o


def text_obj(body, loc, size, material, rotation=(math.pi / 2, 0, 0), align="CENTER"):
    data = bpy.data.curves.new("Screen lettering", "FONT")
    data.body = body
    data.size = size
    data.align_x = align
    data.align_y = "CENTER"
    data.extrude = 0.001
    obj = bpy.data.objects.new("Readable in-world lettering", data)
    bpy.context.collection.objects.link(obj)
    obj.location = loc
    obj.rotation_euler = rotation
    obj.data.materials.append(material)
    return obj


def area_light(name, loc, target, color, energy, size):
    data = bpy.data.lights.new(name, "AREA")
    data.energy = energy
    data.shape = "DISK"
    data.size = size
    data.color = color
    obj = bpy.data.objects.new(name, data)
    bpy.context.collection.objects.link(obj)
    obj.location = loc
    obj.rotation_euler = (Vector(target) - obj.location).to_track_quat("-Z", "Y").to_euler()
    return obj


def look_at(obj, target):
    obj.rotation_euler = (Vector(target) - obj.location).to_track_quat("-Z", "Y").to_euler()


def key(obj, frame, data_path="location"):
    obj.keyframe_insert(data_path=data_path, frame=frame)


def smooth_keys(obj):
    if not obj.animation_data or not obj.animation_data.action:
        return
    # Blender 5.0 removed the legacy Action.fcurves property. New keyframes
    # already default to Bezier interpolation, so only tune curves when the
    # legacy collection exists (Blender 4.4/4.5).
    curves = getattr(obj.animation_data.action, "fcurves", None)
    if curves is None:
        return
    for fc in curves:
        for kp in fc.keyframe_points:
            kp.interpolation = "BEZIER"
            kp.handle_left_type = "AUTO"
            kp.handle_right_type = "AUTO"

def setup_scene():
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.object.delete(use_global=False)
    for datablocks in (bpy.data.materials, bpy.data.curves, bpy.data.cameras, bpy.data.lights):
        for block in list(datablocks):
            if block.users == 0:
                datablocks.remove(block)
    scene = bpy.context.scene
    try:
        scene.render.engine = "BLENDER_EEVEE_NEXT"
    except TypeError:
        scene.render.engine = "BLENDER_EEVEE"
    if hasattr(scene, "eevee") and hasattr(scene.eevee, "taa_render_samples"):
        scene.eevee.taa_render_samples = SAMPLES
    # Keep soft contact and ambient shading when supported by the installed
    # Blender EEVEE version; property names differ between major releases.
    if hasattr(scene, "eevee"):
        for prop, value in (("use_gtao", True), ("gtao_distance", 3.0), ("gtao_factor", 1.25)):
            if hasattr(scene.eevee, prop):
                try:
                    setattr(scene.eevee, prop, value)
                except (TypeError, ValueError):
                    pass
    scene.render.use_motion_blur = True
    if hasattr(scene, "render") and hasattr(scene.render, "motion_blur_shutter"):
        scene.render.motion_blur_shutter = 0.28
    scene.render.resolution_x = WIDTH
    scene.render.resolution_y = HEIGHT
    scene.render.resolution_percentage = 100
    scene.render.fps = FPS
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGB"
    scene.render.film_transparent = False
    scene.render.use_file_extension = True
    scene.render.image_settings.color_depth = "8"
    scene.render.filepath = "//"
    scene.world.color = (0.012, 0.016, 0.03)
    if scene.world.use_nodes:
        scene.world.node_tree.nodes["Background"].inputs["Color"].default_value = (0.012, 0.018, 0.04, 1)
        scene.world.node_tree.nodes["Background"].inputs["Strength"].default_value = 0.18
    try:
        scene.view_settings.view_transform = "AgX"
        scene.view_settings.look = "AgX - Medium High Contrast"
    except (TypeError, ValueError):
        pass
    scene.render.image_settings.color_mode = "RGB"
    # A restrained compositor glow makes emissive phone glass and eyes read as light.
    try:
        scene.use_nodes = True
        nodes = scene.node_tree.nodes
        nodes.clear()
        layers = nodes.new("CompositorNodeRLayers")
        glare = nodes.new("CompositorNodeGlare")
        glare.glare_type = "FOG_GLOW"
        glare.quality = "MEDIUM"
        glare.threshold = 1.35
        glare.size = 7
        comp = nodes.new("CompositorNodeComposite")
        scene.node_tree.links.new(layers.outputs["Image"], glare.inputs["Image"])
        scene.node_tree.links.new(glare.outputs["Image"], comp.inputs["Image"])
    except Exception:
        pass
    return scene


def make_materials():
    return {
        "floor": mat("Midnight polished concrete", (0.025, 0.038, 0.065), 0.25, 0.32),
        "wall": mat("Blue black painted walls", (0.018, 0.028, 0.052), 0.05, 0.78),
        "trim": mat("Cold steel trim", (0.10, 0.16, 0.23), 0.65, 0.25),
        "window": mat("Moonlit glass", (0.018, 0.075, 0.16), 0.15, 0.25, (0.025, 0.11, 0.28), 2.0),
        "desk": mat("Dark walnut desk", (0.10, 0.055, 0.038), 0.05, 0.35),
        "metal": mat("Brushed metal", (0.22, 0.28, 0.35), 0.8, 0.22),
        "screen": mat("Phone glass glow", (0.018, 0.08, 0.17), 0.2, 0.18, (0.05, 0.28, 0.62), 2.8),
        "text": mat("Screen text", (0.75, 0.88, 1.0), 0, 0.35, (0.7, 0.86, 1.0), 1.8),
        "skin": mat("Warm skin", (0.62, 0.38, 0.25), 0, 0.78),
        "hair": mat("Alex dark hair", (0.018, 0.024, 0.04), 0, 0.52),
        "alex": mat("Alex plain white hoodie", (0.78, 0.83, 0.90), 0.0, 0.72),
        "pants": mat("Deep denim", (0.025, 0.045, 0.10), 0.02, 0.8),
        "shoe": mat("White trainers", (0.78, 0.84, 0.91), 0.08, 0.3),
        "noah": mat("Noah red jacket", (0.62, 0.035, 0.06), 0.0, 0.68),
        "noah_pants": mat("Noah dark trousers", (0.035, 0.042, 0.065), 0.02, 0.78),
        "noah_shoe": mat("Noah black sneakers", (0.008, 0.010, 0.016), 0.02, 0.32),
        "blond": mat("Noah golden hair", (0.70, 0.42, 0.09), 0.05, 0.45),
        "unknown": mat("Unknown matte shadow", (0.004, 0.006, 0.012), 0, 0.95),
        "eye": mat("Eye whites", (0.82, 0.88, 0.96), 0, 0.25),
        "pupil": mat("Pupils", (0.006, 0.01, 0.02), 0, 0.2),
        "red": mat("Ominous red emission", (0.5, 0.004, 0.012), 0, 0.2, (1, 0.003, 0.008), 5.0),
        "mouth": mat("Mouth", (0.06, 0.012, 0.018), 0, 0.8),
        "lamp": mat("Ceiling lamp", (0.65, 0.78, 1), 0, 0.3, (0.5, 0.7, 1), 3.0),
    }


def room(m, hallway=False):
    cube("Floor", (0, 0, -0.16), (9 if not hallway else 5.2, 15, 0.3), m["floor"], 0.05)
    if hallway:
        cube("Left corridor wall", (-2.7, 1.8, 2.3), (0.25, 13, 4.8), m["wall"])
        cube("Right corridor wall", (2.7, 1.8, 2.3), (0.25, 13, 4.8), m["wall"])
        cube("Corridor end wall", (0, 8.1, 2.3), (5.6, 0.25, 4.8), m["wall"])
        for y in (-5, -1.5, 2, 5.5):
            cube("Wall inset left", (-2.55, y, 1.6), (0.04, 1.5, 2.6), m["trim"], 0.02)
            cube("Wall inset right", (2.55, y, 1.6), (0.04, 1.5, 2.6), m["trim"], 0.02)
            cube("Ceiling light", (0, y, 4.55), (0.75, 0.32, 0.06), m["lamp"], 0.02)
    else:
        cube("Back wall", (0, 4.8, 2.4), (9, 0.25, 4.9), m["wall"])
        cube("Left wall", (-4.55, 0.2, 2.4), (0.25, 9, 4.9), m["wall"])
        cube("Right wall", (4.55, 0.2, 2.4), (0.25, 9, 4.9), m["wall"])
        # A large steel-framed moonlit window gives the room a readable depth cue.
        cube("Window surround", (-2.35, 4.62, 2.55), (2.15, 0.10, 2.55), m["trim"], 0.04)
        cube("Window glass", (-2.35, 4.54, 2.55), (1.95, 0.035, 2.34), m["window"], 0.015)
        cube("Window mullion", (-2.35, 4.48, 2.55), (0.045, 0.04, 2.34), m["metal"], 0.01)
        cube("Window crossbar", (-2.35, 4.48, 2.55), (1.95, 0.04, 0.045), m["metal"], 0.01)
        # Bed, headboard and a small practical lamp.
        cube("Bed base", (-2.6, 1.2, 0.32), (2.3, 3.4, 0.48), m["desk"], 0.10)
        cube("Bed mattress", (-2.6, 1.12, 0.62), (2.25, 3.25, 0.22), m["shoe"], 0.12)
        cube("Headboard", (-2.6, 2.92, 1.0), (2.35, 0.16, 1.1), m["trim"], 0.06)
        cube("Desk top", (1.5, -0.2, 0.78), (2.9, 1.45, 0.16), m["desk"], 0.06)
        for x in (0.35, 2.65):
            for y in (-0.7, 0.28):
                cube("Desk leg", (x, y, 0.36), (0.12, 0.12, 0.75), m["metal"], 0.02)
        cube("Desk drawer", (1.5, 0.37, 0.52), (1.6, 0.12, 0.25), m["desk"], 0.03)


def phone(m, label, loc=(1.45, -0.2, 1.04), scale=1.0):
    x, y, z = loc
    body = cube("Black aluminium smartphone", loc, (0.62*scale, 0.12*scale, 1.12*scale), m["metal"], 0.075*scale)
    cube("Phone glass", (x, y-0.068*scale, z), (0.55*scale, 0.025*scale, 1.03*scale), m["screen"], 0.055*scale)
    text_obj("00:00", (x, y-0.086*scale, z+0.34*scale), 0.115*scale, m["text"])
    text_obj(label, (x, y-0.087*scale, z-0.12*scale), 0.078*scale, m["text"])
    cube("Camera island", (x, y-0.085*scale, z+0.48*scale), (0.13*scale, 0.02*scale, 0.035*scale), m["metal"], 0.012)
    return body


def character(m, name, loc, hoodie, hair, unknown=False):
    root = empty(name + " root", loc)
    clothing = m["unknown"] if unknown else m[hoodie]
    hairmat = m["unknown"] if unknown else m[hair]
    skin = m["unknown"] if unknown else m["skin"]
    # Lower body and clothing form a compact, detailed block-character silhouette.
    torso = cube(name+" hoodie torso", (0, 0, 1.30), (0.88, 0.52, 0.92), clothing, 0.13, root)
    cube(name+" hoodie hem", (0, -0.005, 0.88), (0.90, 0.54, 0.15), clothing, 0.045, root)
    cube(name+" hood collar", (0, -0.02, 1.78), (0.50, 0.48, 0.22), clothing, 0.08, root)
    head_pivot = empty(name+" head pivot", (0, 0, 1.88), root)
    # A gently bevelled cube keeps the character unmistakably Roblox-shaped.
    cube(name+" square head", (0, 0, 0.34), (0.76, 0.68, 0.80), skin, 0.075, head_pivot)
    # Layered angular hair silhouette.
    cube(name+" hair cap", (0, 0.005, 0.66), (0.79, 0.69, 0.22), hairmat, 0.09, head_pivot)
    cube(name+" fringe", (-0.17, -0.25, 0.56), (0.34, 0.19, 0.23), hairmat, 0.07, head_pivot)
    cube(name+" side hair", (0.32, -0.02, 0.39), (0.13, 0.55, 0.44), hairmat, 0.055, head_pivot)
    # Face: large readable eyes, pupils, brows and an independently animated mouth.
    eye_mat = m["red"] if unknown else m["eye"]
    pupil_mat = m["red"] if unknown else m["pupil"]
    for ex in (-0.145, 0.145):
        sphere(name+" eye", (ex, -0.313, 0.37), (0.083, 0.045, 0.095), eye_mat, head_pivot)
        sphere(name+" pupil", (ex, -0.352, 0.37), (0.036, 0.022, 0.053), pupil_mat, head_pivot)
        brow = cube(name+" eyebrow", (ex, -0.323, 0.50), (0.17, 0.045, 0.045), hairmat, 0.018, head_pivot)
        brow.rotation_euler[1] = -0.12 if ex < 0 else 0.12
    # UNKNOWN has exactly two red eye lights and no visible mouth.
    mouth = cube(name+" mouth", (0, -0.342, 0.16), (0.17, 0.035, 0.045), m["unknown"] if unknown else m["mouth"], 0.015, head_pivot)
    # Drawstrings and pocket details for a more finished animated-film model.
    for sx in (-0.12, 0.12):
        sphere(name+" drawstring tip", (sx, -0.275, 1.49), (0.025, 0.025, 0.16), m["text"] if not unknown else clothing, root)
    cube(name+" hoodie pocket", (0, -0.275, 1.08), (0.43, 0.035, 0.22), clothing, 0.05, root)
    arm_pivots, leg_pivots = [], []
    for side in (-1, 1):
        ap = empty(name+" arm pivot", (side*0.53, 0, 1.62), root)
        cube(name+" sleeve", (0, 0, -0.35), (0.28, 0.39, 0.72), clothing, 0.11, ap)
        sphere(name+" hand", (0, -0.015, -0.75), (0.14, 0.15, 0.15), skin, ap)
        arm_pivots.append(ap)
        lp = empty(name+" leg pivot", (side*0.23, 0, 0.86), root)
        pants_material = m["unknown"] if unknown else (m["noah_pants"] if name.lower() == "noah" else m["pants"])
        shoe_material = m["unknown"] if unknown else (m["noah_shoe"] if name.lower() == "noah" else m["shoe"])
        cube(name+" trouser leg", (0, 0, -0.34), (0.31, 0.39, 0.72), pants_material, 0.065, lp)
        cube(name+" trainer", (0, -0.11, -0.76), (0.35, 0.58, 0.22), shoe_material, 0.055, lp)
        leg_pivots.append(lp)
    return {"root": root, "head": head_pivot, "mouth": mouth, "arms": arm_pivots, "legs": leg_pivots}


def animate_person(person, start, end, walk=False, talk=False):
    root = person["root"]
    root.keyframe_insert(data_path="location", frame=start)
    root.keyframe_insert(data_path="location", frame=end)
    for idx, pivot in enumerate(person["arms"]):
        amplitude = 0.42 if walk else 0.13
        for frame, value in ((start, -amplitude if idx == 0 else amplitude),
                             (start + (end-start)//2, amplitude if idx == 0 else -amplitude),
                             (end, -amplitude if idx == 0 else amplitude)):
            pivot.rotation_euler[0] = value
            key(pivot, frame, "rotation_euler")
        smooth_keys(pivot)
    for idx, pivot in enumerate(person["legs"]):
        amplitude = 0.38 if walk else 0.06
        for frame, value in ((start, amplitude if idx == 0 else -amplitude),
                             (start + (end-start)//2, -amplitude if idx == 0 else amplitude),
                             (end, amplitude if idx == 0 else -amplitude)):
            pivot.rotation_euler[0] = value
            key(pivot, frame, "rotation_euler")
        smooth_keys(pivot)
    head = person["head"]
    for frame, angle in ((start, 0), (start+(end-start)//2, -0.09), (end, 0.04)):
        head.rotation_euler[1] = angle
        key(head, frame, "rotation_euler")
    smooth_keys(head)
    if talk:
        mouth = person["mouth"]
        for frame in range(start, end+1, 5):
            mouth.scale.z = 1.0 if (frame//5) % 2 else 2.4
            key(mouth, frame, "scale")
        smooth_keys(mouth)


def camera_setup(start_loc, start_target, end_loc, end_target, start, end, lens=42):
    data = bpy.data.cameras.new("Cinematic vertical lens")
    cam = bpy.data.objects.new("Cinematic camera", data)
    bpy.context.collection.objects.link(cam)
    cam.location = start_loc
    cam.data.lens = lens
    look_at(cam, start_target)
    key(cam, start)
    key(cam, start, "rotation_euler")
    cam.location = end_loc
    look_at(cam, end_target)
    key(cam, end)
    key(cam, end, "rotation_euler")
    smooth_keys(cam)
    bpy.context.scene.camera = cam
    cam.data.dof.use_dof = True
    cam.data.dof.focus_distance = max(1.0, (Vector(start_target)-Vector(start_loc)).length)
    cam.data.dof.aperture_fstop = 3.8
    return cam


def light_scene(m, scene_no):
    area_light("Cool moon key", (-4.2, -2.2, 5.5), (0, 0, 1.2), (0.32, 0.52, 1.0), 780, 5.0)
    area_light("Warm cinematic fill", (3.5, -1.8, 3.0), (0, 0, 1.2), (1.0, 0.48, 0.24), 340, 4.0)
    area_light("Blue rim light", (0.5, 3.3, 4.0), (0, 0, 1.3), (0.14, 0.36, 1.0), 900, 3.0)
    if scene_no == 5:
        area_light("Crimson reveal backlight", (0, 4.0, 2.8), (0, 1.5, 1.2), (1.0, 0.008, 0.02), 1200, 2.5)
    elif scene_no == 4:
        area_light("Chase corridor practical", (0, -1.5, 4.4), (0, 0, 0), (0.48, 0.68, 1.0), 1000, 2.0)


def build_one_scene(locale, index, duration, out_dir):
    m = make_materials()
    hallway = index == 4
    room(m, hallway)
    scene = bpy.context.scene
    start, end = 1, duration * FPS
    words = TEXT[locale]
    if index == 1:
        # A shallow-focus macro shot: notification light is the visual hook.
        phone(m, words["warning"], (1.5, -0.18, 1.58), 1.28)
        cube("Desk reflection surface", (1.5, -0.15, 0.86), (2.4, 1.6, 0.12), m["desk"], 0.06)
        camera_setup((2.5, -4.8, 2.45), (1.45, -0.15, 1.58),
                     (1.9, -3.8, 2.05), (1.45, -0.15, 1.58), start, end, 58)
    elif index == 2:
        alex = character(m, "Alex", (-0.7, 0.1, 0), "alex", "hair")
        phone(m, words["room"], (1.55, -0.32, 1.36), 0.88)
        animate_person(alex, start, end, talk=True)
        alex["root"].location.x = -0.95
        key(alex["root"], start)
        alex["root"].location.x = -0.58
        key(alex["root"], end)
        camera_setup((3.6, -6.8, 2.6), (0.15, 0, 1.35),
                     (2.65, -5.6, 2.25), (0.2, 0, 1.35), start, end, 44)
    elif index == 3:
        alex = character(m, "Alex", (-0.85, -0.35, 0), "alex", "hair")
        unknown = character(m, "Unknown", (0.9, 2.35, 0), "unknown", "unknown", True)
        phone(m, words["preview"], (1.1, -0.95, 1.45), 1.0)
        # Alex speaks during the phone-camera reveal; preserve a visible mouth beat.
        animate_person(alex, start, end, talk=True)
        animate_person(unknown, start, end, talk=False)
        unknown["root"].location.x = 1.55
        key(unknown["root"], start)
        unknown["root"].location.x = 0.9
        key(unknown["root"], end)
        camera_setup((0.8, -5.8, 2.25), (0.0, 0.15, 1.4),
                     (0.25, -4.8, 2.0), (0.0, 0.3, 1.3), start, end, 50)
    elif index == 4:
        alex = character(m, "Alex", (0, 2.4, 0), "alex", "hair")
        # Alex is running while shouting; keep the mouth animation active.
        animate_person(alex, start, end, walk=True, talk=True)
        alex["root"].location.y = 2.7
        key(alex["root"], start)
        alex["root"].location.y = -1.8
        key(alex["root"], end)
        camera_setup((0.0, -7.5, 1.65), (0, 1.0, 1.25),
                     (0.0, -5.3, 1.7), (0, 0.15, 1.25), start, end, 38)
    elif index == 5:
        unknown = character(m, "Unknown", (0, 2.45, 0), "unknown", "unknown", True)
        phone(m, words["never"], (0.0, -0.95, 0.58), 0.92)
        # UNKNOWN's line is a phone-transmitted whisper, not visible lip-sync.
        animate_person(unknown, start, end, talk=False)
        unknown["root"].location.y = 3.1
        key(unknown["root"], start)
        unknown["root"].location.y = 2.05
        key(unknown["root"], end)
        camera_setup((3.0, -7.2, 2.05), (0, 1.45, 1.25),
                     (1.15, -5.4, 1.9), (0, 1.55, 1.35), start, end, 48)
    else:
        # Part 1 keeps Noah physically off-screen. Only his canonical red
        # jacket sleeve and hand enter the close-up beside the phone.
        cube("Noah red jacket sleeve", (2.15, -0.28, 1.10), (1.05, 0.42, 0.40), m["noah"], 0.12)
        sphere("Noah hand beside phone", (1.62, -0.43, 1.18), (0.22, 0.16, 0.13), m["skin"])
        phone(m, words["friend"], (1.45, -0.3, 1.38), 0.9)
        camera_setup((3.4, -6.8, 2.5), (1.15, -0.05, 1.30),
                     (2.4, -5.5, 2.2), (1.35, -0.05, 1.30), start, end, 58)

    light_scene(m, index)
    if index in (1, 2, 6):
        # Warm practical lamp pool balances the cold moonlight.
        area_light("Desk lamp pool", (2.3, -0.6, 2.5), (1.2, 0.2, 0.5), (1.0, 0.58, 0.28), 230, 1.1)
    if index in (3, 5):
        # A subtle red edge light foreshadows the Unknown character.
        area_light("Subtle warning edge", (1.1, 3.3, 3.0), (0.5, 1.8, 1.2), (1.0, 0.01, 0.025), 520, 2.0)

    scene.frame_start = start
    scene.frame_end = end
    scene.render.filepath = str(out_dir / f"frame_")
    scene.frame_set(start)
    frames_dir = out_dir / f"scene{index:02d}-frames"
    frames_dir.mkdir(parents=True, exist_ok=True)
    scene.render.filepath = str(frames_dir / "frame_")
    bpy.ops.render.render(animation=True)
    still = frames_dir / "frame_0001.png"
    if still.exists():
        shutil.copy2(still, out_dir / f"scene{index:02d}-poster.png")
    clip = out_dir / f"scene{index:02d}.mp4"
    cmd = [
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-framerate", str(FPS), "-i", str(frames_dir / "frame_%04d.png"),
        "-vf", "format=yuv420p",
        "-an", "-c:v", "libx264", "-preset", ENCODE_PRESET, "-crf", str(CRF),
        "-profile:v", "high", "-pix_fmt", "yuv420p",
        "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
        "-g", str(FPS * 2), "-keyint_min", str(FPS * 2), "-sc_threshold", "0", "-bf", "2",
        "-r", str(FPS), "-movflags", "+faststart", str(clip),
    ]
    subprocess.run(cmd, check=True)
    for p in frames_dir.glob("*.png"):
        p.unlink()
    frames_dir.rmdir()
    print(f"3D scene {index}/6 ready: {clip}", flush=True)


def main():
    global FPS, WIDTH, HEIGHT, SAMPLES, CRF, ENCODE_PRESET
    parser = argparse.ArgumentParser()
    parser.add_argument("--locale", choices=("en", "de", "both"), default="both")
    parser.add_argument("--quality", choices=tuple(QUALITY_PRESETS), default="youtube",
                        help="youtube=1080p30, balanced=720p24, preview=540p15")
    args, _ = parser.parse_known_args(sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else [])
    preset = QUALITY_PRESETS[args.quality]
    WIDTH, HEIGHT = preset["width"], preset["height"]
    FPS = preset["fps"]
    SAMPLES = preset["samples"]
    CRF = preset["crf"]
    ENCODE_PRESET = preset["preset"]
    print(f"Render preset: {args.quality} — {WIDTH}x{HEIGHT} @ {FPS} fps, {SAMPLES} samples", flush=True)
    locales = ("en", "de") if args.locale == "both" else (args.locale,)
    root_scenes = ROOT / "assets" / "scenes"
    for locale in locales:
        out_dir = root_scenes / locale
        out_dir.mkdir(parents=True, exist_ok=True)
        for i, duration in enumerate(DURATIONS, start=1):
            print(f"Rendering {locale.upper()} cinematic 3D scene {i}/6 ...", flush=True)
            setup_scene()
            build_one_scene(locale, i, duration, out_dir)
    print("All Blender 3D scene clips have been rendered.", flush=True)


if __name__ == "__main__":
    main()
