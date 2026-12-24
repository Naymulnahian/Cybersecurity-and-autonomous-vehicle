"""Local offline checks. No research data, GPU, or Drive account is required.

Run with Python in an environment containing ultralytics==8.3.200, numpy,
opencv-python, torch and pandas. This checks code, not benchmark performance.
"""
import ast
import contextlib
import io
import json
import os
from pathlib import Path
import sys
import tempfile
from zipfile import ZipFile


ROOT = Path(__file__).resolve().parent


def cell(filename, index):
    return ''.join(json.loads((ROOT / filename).read_text(encoding='utf-8'))['cells'][index]['source'])


def verify():
    import numpy as np
    import torch
    from ultralytics import YOLO

    torch.set_num_threads(2)
    for path in ROOT.glob('*.ipynb'):
        notebook = json.loads(path.read_text(encoding='utf-8'))
        for c in notebook['cells']:
            if c['cell_type'] == 'code':
                ast.parse('\n'.join(s for s in ''.join(c['source']).splitlines() if not s.startswith('%')))
                assert c['outputs'] == [] and c['execution_count'] is None
    print('PASS: four notebooks parse and contain no saved private outputs.')

    with tempfile.TemporaryDirectory() as temp:
        work = Path(temp)
        env = {'WORK':work}
        exec(cell('02_Train_or_Resume_YOLOv8m.ipynb', 7), env)
        explicit = env['ExplicitYOLOv8m'](num_classes=80).eval()
        with contextlib.redirect_stdout(io.StringIO()):
            native = YOLO('yolov8m.yaml').model.eval()
        keys = {k:tuple(v.shape) for k,v in native.state_dict().items()}
        assert keys == {k:tuple(v.shape) for k,v in explicit.state_dict().items()}
        explicit.load_state_dict(native.state_dict(), strict=True)
        inputs = torch.rand(1,3,64,64)
        with torch.inference_mode():
            expected = native(inputs)[0]
            actual = explicit(inputs)[0]
        torch.testing.assert_close(actual, expected, rtol=1e-5, atol=1e-5)
        print('PASS: explicit/native 80-class YOLOv8m keys, shapes and predictions match.')
        del native, explicit

        # Extract the embedded modules without executing Drive or inference cells.
        exec(cell('04_Dual_FoV_Defense_Demo.ipynb', 8), env)
        defense = env['UnifiedDefenseStack'](torch.nn.Identity(), median_kernel=1)
        ramp = np.arange(256, dtype=np.uint8).reshape(16,16,1).repeat(3,axis=2)
        quantized = defense._squeeze_single_image(ramp)
        assert quantized.min() == 0 and quantized.max() == 248
        assert len(np.unique(quantized)) == 32
        assert np.all(quantized.astype(int) <= ramp.astype(int))
        assert np.max(ramp.astype(int)-quantized.astype(int)) <= 7
        with np.errstate(over='ignore'):
            old = np.floor(ramp * 32 / 256) * 8
        assert np.max(old) == 0
        print('PASS: fixed quantization retains 32 levels; original uint8 arithmetic reproduced black output.')

        # Verify class-profile-safe demo selection without opening any raw archive.
        settings = dict(names=['eu_stop','eu_give_way','eu_pedestrian_crossing','eu_speed_limit_30'],size=640,seed=42,sample=True)
        entries = [dict(stem='00000001', shard='frames_000000.zip', source='aiMotive',
                        recording='aiMotive/20231018-191944',split='test',classes=[0],
                        frame='aiMotive/20231018-191944/eu_clip/F_LONGRANGECAM_C/F_LONGRANGECAM_C_0000123')]
        demo_env = dict(env, entries=entries, NAMES=settings['names'], SIZE=640,
                        ARCHIVE=work/'not_needed.zip', RUN=work, checkpoint=work/'not_needed.pt')
        text = cell('04_Dual_FoV_Defense_Demo.ipynb',9).replace('RUN_PAIRED_DEMO = True','RUN_PAIRED_DEMO = False')
        exec(text, demo_env)
        assert demo_env['PAIR_CLIP'] == 'eu_clip' and demo_env['PAIR_FIRST_FRAME'] == 123
        print('PASS: demo clip follows the selected profile instead of a fixed US recording.')

        from collections import Counter, defaultdict
        run = work/'run'
        run.mkdir()
        (run/'prepared_shards').mkdir()
        ready = run/'dataset_ready.json'
        ready.write_text(json.dumps(dict(settings=settings,images=entries)),encoding='utf8')
        with ZipFile(run/'prepared_shards'/entries[0]['shard'],'w') as archive:
            archive.writestr('00000001.jpg',b'image-bytes-for-copy-test')
            archive.writestr('00000001.txt','0 .5 .5 .1 .1\n')

        def save_json(path, value):
            path.write_text(json.dumps(value),encoding='utf8')

        import shutil
        stage_env = dict(WORK=work,RUN=run,Path=Path,ready_file=ready,entries=entries,
                         NAMES=settings['names'],training_only=False,defaultdict=defaultdict,
                         ZipFile=ZipFile,shutil=shutil,save_json=save_json)
        exec(cell('03_Evaluate_Held_Out_Signs.ipynb',7), stage_env)
        config_file = stage_env['stage_local_dataset']({'test'})
        root1 = Path(json.loads(config_file.read_text())['path'])
        staged = root1/'images/test/00000001.jpg'
        assert staged.is_file()
        staged.unlink()
        stage_env['stage_local_dataset']({'test'})
        assert staged.is_file(), 'An incomplete shard marker must not skip missing images.'
        ready.write_text(ready.read_text()+'\n',encoding='utf8')
        config_file = stage_env['stage_local_dataset']({'test'})
        root2 = Path(json.loads(config_file.read_text())['path'])
        assert root1 != root2 and staged.is_file()
        print('PASS: missing staged files are restored and changed manifests use separate directories.')

    print('Offline verification complete. Full Drive/GPU training and label correctness are not certified by this test.')


if __name__ == '__main__':
    verify()
