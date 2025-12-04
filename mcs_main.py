import mcs_cov,mcs_diff
import numpy as np
mcs = []
for i in range(8):
    mcs.append(mcs_cov.convert())
dict = {
    'air': 8,
    'dirt': 9,
    'grass_block': 10,
    'oak_planks': 1,
    'oak_log': 2,
    'glass': 3,
    'oak_fence': 4,
    'ochre_froglight': 5,
    'crafting_table': 6,
    'wooden_door': 7,
    'bed': 11,
    'chest': 12   
}
for i in range(8):
    mcs[i].import_mcs(f'mcs\\house{i+1}.mcstructure')
    mcs[i].cnvert_raw(dict)
generator = mcs_diff.Diffusion3DGenerator()
dat = []
for i in range(8):
    dat.append(mcs[i].struct)
dat = np.array(dat)
for i, sample in enumerate(dat):
    generator.add_sample(sample)
generator.set_diffusion_parameters(rate=0.15, iterations=500)#why?
'''result = generator.generate(target_similarity=0.6, max_iterations=100)
result = result.tolist()
res = mcs_cov.convert()
res.struct = result
#res.fix_door(10,0)
res.reconvert_raw(dict)
#print(np.array(res.struct_raw))
res.mk_structure(f'test.mcstructure')'''
for i in range(10):
    result = generator.generate(target_similarity=0.6, max_iterations=500)
    result = result.tolist()
    res = mcs_cov.convert()
    res.struct = result
    res.reconvert_raw(dict)
    res.mk_structure(f'test{i}.mcstructure')