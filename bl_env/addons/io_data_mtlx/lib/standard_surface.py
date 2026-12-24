# Copyright (c) 2026 Activision Publishing, Inc. and contributors. All Rights Reserved.
# Licensed under the MIT License. See LICENSE file in the project root for details.

import os
import bpy
import MaterialX as mx
from .node_registry import register_materialx_node
from .graph_utils import (
    apply_default_values,
    create_blender_node,
    blender_from_color4_bundle,
    blender_from_vector4_bundle,
    blender_to_color4_bundle,
    blender_to_vector4_bundle,
    )


@register_materialx_node("ND_standard_surface_surfaceshader")
def ND_standard_surface_surfaceshader(tree: bpy.types.NodeTree, mx_node: mx.Node):
    ShaderNodeBsdfPrincipled_2 = create_blender_node(tree, mx_node, 'ShaderNodeBsdfPrincipled')
    ShaderNodeBsdfPrincipled_2.update()
    ShaderNodeBsdfPrincipled_2.inputs['Base Color'].default_value = (0.800000011920929, 0.800000011920929, 0.800000011920929, 1.0)
    ShaderNodeBsdfPrincipled_2.update()
    ShaderNodeBsdfPrincipled_2.inputs['Metallic'].default_value = 0.0
    ShaderNodeBsdfPrincipled_2.update()
    ShaderNodeBsdfPrincipled_2.inputs['Roughness'].default_value = 0.5
    ShaderNodeBsdfPrincipled_2.update()
    ShaderNodeBsdfPrincipled_2.inputs['IOR'].default_value = 1.4500000476837158
    ShaderNodeBsdfPrincipled_2.update()
    ShaderNodeBsdfPrincipled_2.inputs['Alpha'].default_value = 1.0
    ShaderNodeBsdfPrincipled_2.update()
    ShaderNodeBsdfPrincipled_2.inputs['Normal'].default_value = (0.0, 0.0, 0.0)
    ShaderNodeBsdfPrincipled_2.update()
    ShaderNodeBsdfPrincipled_2.inputs['Diffuse Roughness'].default_value = 0.0
    ShaderNodeBsdfPrincipled_2.update()
    ShaderNodeBsdfPrincipled_2.inputs['Subsurface Weight'].default_value = 0.0
    ShaderNodeBsdfPrincipled_2.update()
    ShaderNodeBsdfPrincipled_2.inputs['Subsurface Radius'].default_value = (1.0, 0.20000000298023224, 0.10000000149011612)
    ShaderNodeBsdfPrincipled_2.update()
    ShaderNodeBsdfPrincipled_2.inputs['Subsurface Scale'].default_value = 0.05000000074505806
    ShaderNodeBsdfPrincipled_2.update()
    ShaderNodeBsdfPrincipled_2.inputs['Subsurface Anisotropy'].default_value = 0.0
    ShaderNodeBsdfPrincipled_2.update()
    ShaderNodeBsdfPrincipled_2.inputs['Specular IOR Level'].default_value = 0.5
    ShaderNodeBsdfPrincipled_2.update()
    ShaderNodeBsdfPrincipled_2.inputs['Specular Tint'].default_value = (1.0, 1.0, 1.0, 1.0)
    ShaderNodeBsdfPrincipled_2.update()
    ShaderNodeBsdfPrincipled_2.inputs['Anisotropic'].default_value = 0.0
    ShaderNodeBsdfPrincipled_2.update()
    ShaderNodeBsdfPrincipled_2.inputs['Anisotropic Rotation'].default_value = 0.0
    ShaderNodeBsdfPrincipled_2.update()
    ShaderNodeBsdfPrincipled_2.inputs['Tangent'].default_value = (0.0, 0.0, 0.0)
    ShaderNodeBsdfPrincipled_2.update()
    ShaderNodeBsdfPrincipled_2.inputs['Transmission Weight'].default_value = 0.0
    ShaderNodeBsdfPrincipled_2.update()
    ShaderNodeBsdfPrincipled_2.inputs['Coat Weight'].default_value = 0.0
    ShaderNodeBsdfPrincipled_2.update()
    ShaderNodeBsdfPrincipled_2.inputs['Coat Roughness'].default_value = 0.029999999329447746
    ShaderNodeBsdfPrincipled_2.update()
    ShaderNodeBsdfPrincipled_2.inputs['Coat IOR'].default_value = 1.5
    ShaderNodeBsdfPrincipled_2.update()
    ShaderNodeBsdfPrincipled_2.inputs['Coat Tint'].default_value = (1.0, 1.0, 1.0, 1.0)
    ShaderNodeBsdfPrincipled_2.update()
    ShaderNodeBsdfPrincipled_2.inputs['Coat Normal'].default_value = (0.0, 0.0, 0.0)
    ShaderNodeBsdfPrincipled_2.update()
    ShaderNodeBsdfPrincipled_2.inputs['Sheen Weight'].default_value = 0.0
    ShaderNodeBsdfPrincipled_2.update()
    ShaderNodeBsdfPrincipled_2.inputs['Sheen Roughness'].default_value = 0.5
    ShaderNodeBsdfPrincipled_2.update()
    ShaderNodeBsdfPrincipled_2.inputs['Sheen Tint'].default_value = (1.0, 1.0, 1.0, 1.0)
    ShaderNodeBsdfPrincipled_2.update()
    ShaderNodeBsdfPrincipled_2.inputs['Emission Color'].default_value = (1.0, 1.0, 1.0, 1.0)
    ShaderNodeBsdfPrincipled_2.update()
    ShaderNodeBsdfPrincipled_2.inputs['Emission Strength'].default_value = 0.0
    ShaderNodeBsdfPrincipled_2.update()
    ShaderNodeBsdfPrincipled_2.inputs['Thin Film Thickness'].default_value = 0.0
    ShaderNodeBsdfPrincipled_2.update()
    ShaderNodeBsdfPrincipled_2.inputs['Thin Film IOR'].default_value = 1.3300000429153442
    ShaderNodeBsdfPrincipled_2.update()
    ShaderNodeMix_3 = create_blender_node(tree, mx_node, 'ShaderNodeMix')
    ShaderNodeMix_3.update()
    ShaderNodeMix_3.data_type = 'RGBA'
    ShaderNodeMix_3.update()
    ShaderNodeMix_3.blend_type = 'MULTIPLY'
    ShaderNodeMix_3.update()
    ShaderNodeMix_3.inputs[0].default_value = 1.0
    ShaderNodeMix_3.update()
    ShaderNodeMix_3.inputs[6].default_value = (0.6038432121276855, 0.603837251663208, 0.6038312911987305, 1.0)
    ShaderNodeMix_3.update()
    ShaderNodeMix_3.inputs[7].default_value = (0.5, 0.5, 0.5, 1.0)
    ShaderNodeMix_3.update()
    ShaderNodeHueSaturation_4 = create_blender_node(tree, mx_node, 'ShaderNodeHueSaturation')
    ShaderNodeHueSaturation_4.update()
    ShaderNodeHueSaturation_4.inputs[0].default_value = 0.0
    ShaderNodeHueSaturation_4.update()
    ShaderNodeHueSaturation_4.inputs[1].default_value = 1.0
    ShaderNodeHueSaturation_4.update()
    ShaderNodeHueSaturation_4.inputs[2].default_value = 1.0
    ShaderNodeHueSaturation_4.update()
    ShaderNodeHueSaturation_4.inputs[3].default_value = 1.0
    ShaderNodeHueSaturation_4.update()
    ShaderNodeHueSaturation_4.inputs[4].default_value = (0.9971059560775757, 1.0, 1.0, 1.0)
    ShaderNodeHueSaturation_4.update()
    ShaderNodeMix_5 = create_blender_node(tree, mx_node, 'ShaderNodeMix')
    ShaderNodeMix_5.update()
    ShaderNodeMix_5.data_type = 'RGBA'
    ShaderNodeMix_5.update()
    ShaderNodeMix_5.blend_type = 'MULTIPLY'
    ShaderNodeMix_5.update()
    ShaderNodeMix_5.inputs[0].default_value = 1.0
    ShaderNodeMix_5.update()
    ShaderNodeMix_5.inputs[6].default_value = (0.6038432121276855, 0.603837251663208, 0.6038312911987305, 1.0)
    ShaderNodeMix_5.update()
    ShaderNodeMix_5.inputs[7].default_value = (0.5, 0.5, 0.5, 1.0)
    ShaderNodeMix_5.update()
    ShaderNodeHueSaturation_6 = create_blender_node(tree, mx_node, 'ShaderNodeHueSaturation')
    ShaderNodeHueSaturation_6.update()
    ShaderNodeHueSaturation_6.inputs[0].default_value = 0.0
    ShaderNodeHueSaturation_6.update()
    ShaderNodeHueSaturation_6.inputs[1].default_value = 1.0
    ShaderNodeHueSaturation_6.update()
    ShaderNodeHueSaturation_6.inputs[2].default_value = 1.0
    ShaderNodeHueSaturation_6.update()
    ShaderNodeHueSaturation_6.inputs[3].default_value = 1.0
    ShaderNodeHueSaturation_6.update()
    ShaderNodeHueSaturation_6.inputs[4].default_value = (0.9971059560775757, 1.0, 1.0, 1.0)
    ShaderNodeHueSaturation_6.update()
    mx_node_inputs = {}
    mx_node_outputs = {}
    mx_node_outputs['out'] = ShaderNodeBsdfPrincipled_2.outputs[0]
    tree.links.new(ShaderNodeMix_3.outputs[2], ShaderNodeBsdfPrincipled_2.inputs['Base Color'])
    mx_node_inputs['base'] = ShaderNodeHueSaturation_4.inputs[2]
    tree.links.new(ShaderNodeHueSaturation_4.outputs[0], ShaderNodeMix_3.inputs[6])
    mx_node_inputs['base_color'] = ShaderNodeMix_3.inputs[7]
    mx_node_inputs['metalness'] = ShaderNodeBsdfPrincipled_2.inputs['Metallic']
    mx_node_inputs['diffuse_roughness'] = ShaderNodeBsdfPrincipled_2.inputs['Diffuse Roughness']
    tree.links.new(ShaderNodeHueSaturation_6.outputs[0], ShaderNodeMix_5.inputs[6])
    mx_node_inputs['specular'] = ShaderNodeHueSaturation_6.inputs[2]
    mx_node_inputs['specular_color'] = ShaderNodeMix_5.inputs[7]
    tree.links.new(ShaderNodeMix_5.outputs[2], ShaderNodeBsdfPrincipled_2.inputs['Specular Tint'])
    mx_node_inputs['specular_IOR'] = ShaderNodeBsdfPrincipled_2.inputs['Specular IOR Level']
    mx_node_inputs['specular_anisotropy'] = ShaderNodeBsdfPrincipled_2.inputs['Anisotropic']
    mx_node_inputs['specular_rotation'] = ShaderNodeBsdfPrincipled_2.inputs['Anisotropic Rotation']
    mx_node_inputs['specular_roughness'] = ShaderNodeBsdfPrincipled_2.inputs['Roughness']
    mx_node_inputs['transmission'] = ShaderNodeBsdfPrincipled_2.inputs['Transmission Weight']
    mx_node_inputs['subsurface'] = ShaderNodeBsdfPrincipled_2.inputs['Subsurface Weight']
    mx_node_inputs['subsurface_radius'] = ShaderNodeBsdfPrincipled_2.inputs['Subsurface Radius']
    mx_node_inputs['subsurface_scale'] = ShaderNodeBsdfPrincipled_2.inputs['Subsurface Scale']
    mx_node_inputs['subsurface_anisotropy'] = ShaderNodeBsdfPrincipled_2.inputs['Subsurface Anisotropy']
    mx_node_inputs['sheen'] = ShaderNodeBsdfPrincipled_2.inputs['Sheen Weight']
    mx_node_inputs['sheen_color'] = ShaderNodeBsdfPrincipled_2.inputs['Sheen Tint']
    mx_node_inputs['sheen_roughness'] = ShaderNodeBsdfPrincipled_2.inputs['Sheen Roughness']
    mx_node_inputs['coat'] = ShaderNodeBsdfPrincipled_2.inputs['Coat Weight']
    mx_node_inputs['coat_color'] = ShaderNodeBsdfPrincipled_2.inputs['Coat Tint']
    mx_node_inputs['coat_roughness'] = ShaderNodeBsdfPrincipled_2.inputs['Coat Roughness']
    mx_node_inputs['coat_ior'] = ShaderNodeBsdfPrincipled_2.inputs['Coat IOR']
    mx_node_inputs['coat_normal'] = ShaderNodeBsdfPrincipled_2.inputs['Coat Normal']
    mx_node_inputs['thin_film_thickness'] = ShaderNodeBsdfPrincipled_2.inputs['Thin Film Thickness']
    mx_node_inputs['thin_film_IOR'] = ShaderNodeBsdfPrincipled_2.inputs['Thin Film IOR']
    mx_node_inputs['emission'] = ShaderNodeBsdfPrincipled_2.inputs['Emission Strength']
    mx_node_inputs['emission_color'] = ShaderNodeBsdfPrincipled_2.inputs['Emission Color']
    mx_node_inputs['normal'] = ShaderNodeBsdfPrincipled_2.inputs['Normal']
    mx_node_inputs['tangent'] = ShaderNodeBsdfPrincipled_2.inputs['Tangent']
    apply_default_values(mx_node, mx_node_inputs)
    return (ShaderNodeBsdfPrincipled_2,ShaderNodeMix_3,ShaderNodeHueSaturation_4,ShaderNodeMix_5,ShaderNodeHueSaturation_6), mx_node_inputs, mx_node_outputs