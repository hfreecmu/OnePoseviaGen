import os
import torch
import numpy as np
from PIL import Image

from trellis.pipelines import TrellisImageTo3DPipeline
from trellis.utils import postprocessing_utils as postprocessing_utils_hi3dgen

MAX_SEED = np.iinfo(np.int32).max

IMAGE_PATH = '/home/hfreeman/Downloads/test_im.png'
OUTPUT_DIR = '/home/hfreeman/harry_ws/repos/pruner_track/datasets/DEMOS/sugar_rotate/demos/GX010284/meshes/sugar_1/mesh_gen'

hi3dgen_pipeline = TrellisImageTo3DPipeline.from_pretrained("checkpoints/OnePoseViaGen/Hi3DGen_Color")
hi3dgen_pipeline.cuda()

image = Image.open(IMAGE_PATH)
with torch.no_grad():
    outputs = hi3dgen_pipeline.run(
        image,
        seed=np.random.randint(0, MAX_SEED),
        formats=["mesh", "gaussian"],
        preprocess_image=True,
        sparse_structure_sampler_params={
            "steps": 12,
            "cfg_strength": 7.5,
        },
        slat_sampler_params={
            "steps": 25,
            "cfg_strength": 15,
        },
    )

generated_mesh = outputs['mesh'][0]
generated_gs = outputs['gaussian'][0]

trimesh_mesh = postprocessing_utils_hi3dgen.to_trimesh(generated_gs, generated_mesh, verbose=False)

glb_path = os.path.join(OUTPUT_DIR, 'orig.glb')
trimesh_mesh.export(glb_path)

obj_path = os.path.join(OUTPUT_DIR, 'orig.obj')
trimesh_mesh.export(obj_path, include_normals=True)

ply_path = os.path.join(OUTPUT_DIR, 'orig.ply')
trimesh_mesh.export(ply_path)

splat_path = os.path.join(OUTPUT_DIR, 'splat.ply')
generated_gs.save_ply(splat_path)