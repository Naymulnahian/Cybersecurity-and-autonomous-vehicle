# Dual-FoV Baseline Model: four Colab notebooks

This is a single-frame YOLOv8m baseline adapted from the Dual-FoV research direction, plus a separate qualitative defense demonstration. It is not a reproduction of the complete paper or its reported benchmark scores.

## Run in order

| Part | Open in Colab | Purpose |
|---|---|---|
| 1 | [Prepare aiMotive](https://colab.research.google.com/github/Naymulnahian/Cybersecurity-and-autonomous-vehicle/blob/codex/initial-import/outputs/Dual_FoV_Baseline_Model/01_Prepare_aiMotive.ipynb) | Project labels, prepare images, inspect boxes, and freeze recording-level splits. CPU runtime is sufficient. |
| 2 | [Train or resume YOLOv8m](https://colab.research.google.com/github/Naymulnahian/Cybersecurity-and-autonomous-vehicle/blob/codex/initial-import/outputs/Dual_FoV_Baseline_Model/02_Train_or_Resume_YOLOv8m.ipynb) | Verify the explicit detector graph, train on a CUDA GPU, and save resumable checkpoints to Drive. |
| 3 | [Evaluate held-out signs](https://colab.research.google.com/github/Naymulnahian/Cybersecurity-and-autonomous-vehicle/blob/codex/initial-import/outputs/Dual_FoV_Baseline_Model/03_Evaluate_Held_Out_Signs.ipynb) | Evaluate the validation-selected detector on held-out images. A T4 GPU is required by the notebook. |
| 4 | [Defense demonstration](https://colab.research.google.com/github/Naymulnahian/Cybersecurity-and-autonomous-vehicle/blob/codex/initial-import/outputs/Dual_FoV_Baseline_Model/04_Dual_FoV_Defense_Demo.ipynb) | Visualize adapted defense and temporal aggregation on synchronized camera pairs. This does not calculate defense mAP or attack success rate. |

Use the same `RUNS_DIR` and `RUN_NAME` in every part. The audited notebooks default to a new run named `aimotive-eu-audited-sample`, so they do not overwrite the earlier experiment. Start with `SAMPLE_MODE = True`. For a full run, choose a new name, set `SAMPLE_MODE = False` in Part 1, and inspect the label previews and composition report before training.

The raw aiMotive ZIP must already be accessible through your mounted Drive. A Python `dataset.py` file does not contain the images or annotations. These notebooks do not fetch or combine Waymo, Udacity, or Texas data. Large datasets and trained weights are not included in this GitHub upload.

Part 2 pauses after `MAX_EPOCHS_THIS_SESSION` additional epochs and resumes from the last completed checkpoint when rerun. The default full schedule is 30 epochs; a sample or training-only pilot runs one epoch. Completed epochs, optimizer state, history, and the selected checkpoint are recorded on Drive. Use normal permitted compute access; this staging design does not require multiple accounts.

## Architecture and source audit

Primary sources:

- Joshi, Koda, and Phadke (2026), [Sequence-Preserving Dual-FoV Defense for Traffic Sign and Light Recognition in Autonomous Vehicles](https://doi.org/10.3390/s26051737), *Sensors* 26(5), 1737.
- [Authors' repository](https://github.com/abhishekjoshi007/Dual-FoV-Temporal-Robustness-for-Traffic-Light-and-Sign-Recognition-Hybrid-Attack-Defense).

The explicit architecture in Parts 2–4 is a Python implementation of standard YOLOv8m for Ultralytics 8.3.200. Offline verification confirmed matching state-dictionary keys, tensor shapes, and predictions against the standard 80-class YOLOv8m graph after loading identical weights. Training adapts its output head to the chosen sign classes. The detector is a CNN; no ViT is included.

The local `experiment` detector wrapper, defense stack, and temporal voting files matched the local upstream copies in executable Python structure. Part 4 embeds adapted copies with their upstream license. The explicit detector construction, Colab handoffs, and aiMotive projection implementation are local adaptations, not code claimed to have been written by the paper authors.

| Component | This implementation | Paper comparison |
|---|---|---|
| Detector | Standard YOLOv8m, explicit Python construction | Same detector family as the paper's YOLOv8m baseline. |
| Classes | Four selected EU or US sign classes | Does not reproduce the complete sign/light task. |
| Data | Available aiMotive recordings, custom frozen split | Paper describes a curated four-source benchmark. |
| Training | 30-epoch full schedule, or one-epoch sample | Paper Section 5.2 reports 100 epochs with early stopping. |
| Detector evaluation | P, R, mean per-class F1, mAP50, mAP50–95 | This evaluates the detector without defense. |
| Defense evaluation | Qualitative paired-camera example | No complete defense benchmark, adaptive-attack evaluation, ASR, or safety claim. |

## Corrections made before uploading

- Fixed unsigned 8-bit overflow in the embedded feature-squeezing calculation. The original arithmetic produced a black image in the regression test; the corrected 5-bit calculation preserves 32 intensity levels.
- Fixed unsigned arithmetic in the embedded temporal frame-quality contrast calculation.
- Replaced the fixed California demo clip with a positive clip selected from the current frozen dataset and class profile.
- Isolated staged local datasets by manifest hash, preventing old images from contaminating a changed split. Missing staged files are restored even when an old completion marker exists.
- Added a standard-architecture check, background and class counts, prepared sign-size statistics, environment recording, and clearer metric descriptions.
- Disabled automatic mixing of an existing YOLO export with raw frames by default. Optional background sampling is explicit, applies only to training, and is recorded in the frozen manifest. `MAX_TRAIN_BACKGROUND_RATIO = None` keeps all selected training frames.

## Why the earlier mAP was low

The [reported output](results/REPORTED_RESULTS.md) is from the earlier Colab run, before these corrections. The [original Colab graphs and CSV files](results/colab_original_run/README.md) are now included, with training-loss curves, precision–recall and F1 curves, and confusion matrices. They are not new results produced by the audited notebooks.

The earlier preprocessing resized full road images to a maximum dimension of 640 pixels. Distant signs can consequently occupy only a few pixels. The old full-run path also retained recordings with no selected EU sign labels, creating a background-heavy training set. These are important data-quality and training-balance concerns, not proof that YOLOv8m's graph is incorrect.

Projected 3D cuboids still need visual validation against visible sign faces. Projection alone does not establish correct sign orientation, visibility, or occlusion handling. A projection error has not been established or fully ruled out here.

The feature-squeezing defect affects Part 4; it does **not** explain the earlier Part 3 detector score, because Part 3 does not apply the defense. The paper's headline score and this experiment also differ in dataset, classes, training protocol, and evaluation pipeline. In addition, mAP50 and mAP50–95 are different metrics. They must not be compared as though they were interchangeable classification accuracy.

Before another expensive full run, inspect projected boxes and visible sign crops, check the background ratio, and pilot image resolution on training/validation data. Increasing `IMAGE_SIZE` to 1280 requires rebuilding from original images in a new run; enlarging already resized images cannot recover lost detail. Keep a final test set untouched while making design decisions. No accuracy improvement is claimed yet.

## Verification and remaining limitations

Run `python verify_notebooks.py` with the pinned Ultralytics version and its dependencies. The [saved verification output](results/offline_verification.txt) records the actual offline checks. These cover notebook parsing, architecture equivalence, quantization behavior, demo selection, and dataset staging. They do not certify original annotation correctness, full Drive access, GPU training completion, or paper reproduction.

Part 4 retains upstream approximations: confidence smoothing after NMS is not logit-based class calibration; entropy over detected-object scores is not class uncertainty; temporal aggregation uses centered windows and unaligned boxes with class-agnostic NMS. It should not be presented as a validated real-time tracking or complete geometric fusion system.

Original dataset permissions and third-party software licenses continue to apply. The embedded upstream license is preserved. No dataset redistribution is included.
