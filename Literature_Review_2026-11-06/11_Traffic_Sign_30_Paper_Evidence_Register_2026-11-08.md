# Traffic sign VLM robustness — ৩০টি paper-এর evidence register

৮ নভেম্বর ২০২৬। এই R01–R30 ID শুধু এই নতুন review-এর জন্য। এগুলো আগের P01–P50 numbering নয়। পুরোনো collection থেকে ব্যবহৃত paper-এর P number নিচে আছে।

## Charter
লক্ষ্য: compact VLM traffic-sign understanding-এ pixel attack ও defense নিয়ে thesis decision-এর জন্য এক পাতার LR। Scope: adversarial visual perception; object: sign class ও দরকারি অর্থ; subject: ৩০টি নির্বাচিত paper-এর methods, experiments এবং সীমাবদ্ধতা। Type: exploratory—চূড়ান্ত model/architecture বাছাই হয়নি।

প্রশ্ন: Q1 কী আগে হয়েছে? Q2 কোন নির্দিষ্ট threat বা semantic task এখনো যাচাই করা দরকার? Q3 এক GPU-তে কোন pilot বাস্তবসম্মত?

## Canonical sources
১. মূল paper ও publisher/proceedings/author preprint—methods/results/limitations-এর প্রধান evidence। ২. Official dataset/model documentation—বাস্তব access ও checkpoint specifications। ৩. SciSpace discovery index—paper খোঁজার জন্য; গুরুত্বপূর্ণ claim মূল full text-এ যাচাই করা হয়েছে। Search snippets-কে পূর্ণ paper reading বলা হয়নি।

## Findings ledger
৩০টি selected paper: ২৯টির সম্পূর্ণ PDF text পাওয়া গেছে; R16-এর publisher HTML full text পড়া হয়েছে। Methods/results/limitations-এর প্রাসঙ্গিক অংশ focused reading করা হয়েছে। সব পৃষ্ঠা শব্দে শব্দে বিশ্লেষণ, code audit, ফল পুনরুৎপাদন বা exhaustive systematic search দাবি করা হচ্ছে না।

| Evidence | সিদ্ধান্তের ভিত্তি | প্রশ্ন |
|---|---|---|
| F1 — R01,R06–R07,R09–R10,R18 | Pixel, patch ও driving VLM attack প্রতিষ্ঠিত। | Q1 |
| F2 — R08,R11–R14,R16–R17,R30 | Detector, robust training, purification/masking ও adaptive evaluation-এর prior art আছে। | Q1,Q2 |
| F3 — R13,R14 | Transferred/unseen attack আর direct defense-aware attack এক setting নয়; LAMDA নিজে পরেরটিকে future work বলে। | Q2 |
| F4 — R15,R21,R27–R30 | ছোট-model sign evaluation, attribute reasoning, cue preservation ও abstention এককভাবে নতুন ধারণা নয়। | Q1,Q2 |
| F5 — R02,R19–R26 | সঠিক split, objective semantics, visual controls ও বাস্তব memory profiling দরকার। | Q3 |

## Scope filter
Training-time backdoor, network intrusion ও অপ্রাসঙ্গিক generic jailbreak-কে এই ৩০টির core scope-এ রাখা হয়নি। R27–R28 আগের VPI topic-এর সঙ্গে boundary comparison; pixel sign-recognition defense-এর প্রমাণ হিসেবে ব্যবহার করা হয়নি।

## Object filter
Generative VLM, CLIP-style two-encoder VLM এবং language-guided image classifier আলাদা। Detection AUC, GPT score, exact class accuracy ও driving score পরস্পর বিনিময়যোগ্য নয়। Crop-level ফল real-car safety প্রমাণ করে না। R30-এর সংজ্ঞায় অসঙ্গতি থাকায় সংখ্যাগুলো recommendation-এর ভিত্তি করা হয়নি।

## Conclusions
F1–F5 অনুযায়ী প্রস্তাবিত পথ: প্রথমে compact VLM-এর sign-number/direction fidelity নিয়ে transfer বনাম direct/adaptive threat-এর সীমিত pilot; তারপর evidence অনুযায়ী improvement বা topic refinement। LAMDA adaptive audit অপেক্ষাকৃত ছোট classifier-ভিত্তিক বিকল্প, তবে সেটি generative VLM thesis-এর scope পরিবর্তন। কোনো first/novelty/acceptance guarantee দেওয়া হচ্ছে না।

## Next steps
১. Official GTSRB split ও sign-label mapping সংগ্রহ/যাচাই। ২. ৫০টি stratified pilot image-এ clean ability এবং GPU forward/backward memory profile। ৩. Same-image matched attack/control/defense test। ৪. দুই checkpoint ও held-out sign groups-এ বড় study-এর আগে failure ও contribution যাচাই। Experiments এই review-তে চালানো হয়নি।

## Risks and unresolved questions
- GPU VRAM এখনো জানা নেই; gradient attack-এর feasibility inference memory দিয়ে নির্ধারণ করা যাবে না।
- নতুন paper-এর code, trained checkpoints, dataset download এবং license/access এই review-তে সম্পূর্ণ operationalভাবে যাচাই করা হয়নি। Code available লেখা author report, execution test নয়।
- R09 journal DOI এই দিনের web resolver-এ খুলেনি; preprint full text যাচাই হয়েছে, journal-version equivalence পুনরায় যাচাই প্রয়োজন। R15-এর সম্ভাব্য journal status নিশ্চিত করা যায়নি; preprint হিসেবে লেখা হয়েছে।
- R16 institutional PDF time out; publisher HTML Sections 3–6 ব্যবহার করা হয়েছে। R30 p.16-এর displayed ASR expression আলাদাভাবে যাচাই প্রয়োজন।
- Search ৮ নভেম্বর ২০২৬ পর্যন্ত এই focused question-এ bounded; সব প্রকাশনা অন্তর্ভুক্ত বা proposed intersection আগে কেউ করেনি—এমন দাবি নয়।

## Minimal evaluation definitions
- Clean accuracy = clean input-এ সঠিক উত্তর / সব test sample। একই নিয়মে attacked accuracy।
- Conditional ASR = clean-এ সঠিক sample-গুলোর মধ্যে attack-এ ভুল হওয়া sample / clean-এ সঠিক sample। Targeted attack হলে নির্দিষ্ট target outcome পূরণ আলাদা করে মাপতে হবে।
- Attribute accuracy = প্রযোজ্য ও যাচাইকৃত number বা direction field সঠিক / ঐ attribute-এর সব eligible sample। Class accuracy থেকে এটি আলাদা।
- Defense-induced clean error = defense ছাড়া clean-এ সঠিক কিন্তু defense-এর পরে ভুল / defense ছাড়া clean-এ সঠিক sample।
- Abstention থাকলে coverage এবং accepted error report করুন; সব উত্তর বাদ দিয়ে accuracy বাড়ানোকে robustness বলা যাবে না। Latency একই hardware, token budget ও batch setting-এ measure করতে হবে।

## Paper records
প্রতিটি record-এ “Authors” এবং “Review observation” আলাদা করা হয়েছে। “Review observation” paper-এর পরীক্ষার সীমা থেকে এই review-এর ব্যাখ্যা; বিশ্বসাহিত্যে অনুপস্থিতির প্রমাণ নয়। Locator-এর PDF page হলো downloaded version-এর physical page।

### R01 — Robust Physical-World Attacks on Deep Learning Visual Classification

- Authors: Kevin Eykholt; Ivan Evtimov; Earlence Fernandes; Bo Li; Amir Rahmati; Chaowei Xiao; Atul Prakash; Tadayoshi Kohno; Dawn Song
- Year / venue: 2018 — CVPR 2018
- Original source: [Robust Physical-World Attacks on Deep Learning Visual Classification](https://openaccess.thecvf.com/content_cvpr_2018/html/Eykholt_Robust_Physical-World_Attacks_CVPR_2018_paper.html)
- Role: Foundation — Physical sign attack foundation; newly checked source for this focused review
- Dataset / model / method: RP2 optimizes printable perturbations under physical transformations; LISA/GTSRB-style sign CNNs; stationary and drive-by evaluation.
- Reported finding: Physical viewpoint variation and attack success conditional on a correctly classified clean counterpart were already studied.
- Limitations / research gaps: Review observation: classifier-specific physical experiments do not establish generative VLM robustness or full vehicle safety.
- Recommendation for this thesis: Use paired clean/attacked signs and a clearly stated threat model; do not claim that pixel attacks on signs are new.
- Evidence locator: Sections 3-5; PDF pp.4-8
- Reading depth: Full text available; focused methods/results/limitations passages checked. Not a line-by-line proof audit or replication.

### R02 — Reliable Evaluation of Adversarial Robustness with an Ensemble of Diverse Parameter-free Attacks

- Authors: Francesco Croce; Matthias Hein
- Year / venue: 2020 — ICML 2020
- Original source: [Reliable Evaluation of Adversarial Robustness with an Ensemble of Diverse Parameter-free Attacks](https://proceedings.mlr.press/v119/croce20b.html)
- Role: Foundation — Evaluation validity; newly checked source for this focused review
- Dataset / model / method: AutoAttack combines APGD-CE, APGD-DLR, FAB and Square attacks; evaluates image classifiers on established image benchmarks.
- Reported finding: An attack ensemble exposes defenses whose reported robustness was overestimated under weaker evaluation.
- Limitations / research gaps: Review observation: classification-logit attacks are not automatically suitable for free-form VLM answers.
- Recommendation for this thesis: Use a strong differentiable class-scoring objective where valid; test the complete defense and disclose attack iterations, restarts and budgets.
- Evidence locator: Sections 3-6; Tables 1-2
- Reading depth: Full text available; focused methods/results/limitations passages checked. Not a line-by-line proof audit or replication.

### R03 — Understanding Zero-Shot Adversarial Robustness for Large-Scale Models

- Authors: Chengzhi Mao; Scott Geng; Junfeng Yang; Xin Wang; Carl Vondrick
- Year / venue: 2023 — ICLR 2023
- Original source: [Understanding Zero-Shot Adversarial Robustness for Large-Scale Models](https://openreview.net/forum?id=P4bXCawRi5J)
- Role: Supporting — Robust encoder training; newly checked source for this focused review
- Dataset / model / method: TeCoA uses text-guided contrastive adversarial training of CLIP; model fine-tuning and visual prompting; ImageNet adaptation and multiple zero-shot datasets.
- Reported finding: Language supervision can preserve transfer of adversarial robustness better than ordinary adaptation in the tested setting.
- Limitations / research gaps: Review observation: zero-shot classification evidence does not directly validate exact road-sign digits, arrows or downstream vehicle actions.
- Recommendation for this thesis: Include language-guided and ordinary visual baselines; distinguish class recognition from sign meaning.
- Evidence locator: Sections 3-4; Table 1; Appendix A
- Reading depth: Full text available; focused methods/results/limitations passages checked. Not a line-by-line proof audit or replication.

### R04 — Robust CLIP: Unsupervised Adversarial Fine-Tuning of Vision Embeddings for Robust Large Vision-Language Models

- Authors: Christian Schlarmann; Naman Deep Singh; Francesco Croce; Matthias Hein
- Year / venue: 2024 — ICML 2024
- Original source: [Robust CLIP: Unsupervised Adversarial Fine-Tuning of Vision Embeddings for Robust Large Vision-Language Models](https://proceedings.mlr.press/v235/schlarmann24a.html)
- Role: Core — Robust VLM defense; newly checked source for this focused review
- Dataset / model / method: FARE adversarially fine-tunes CLIP image embeddings while preserving clean embeddings; OpenFlamingo/LLaVA captioning, VQA and zero-shot classification.
- Reported finding: Robust CLIP encoders improve tested downstream robustness without retraining the compatible downstream LVLM.
- Limitations / research gaps: Review observation: compatible CLIP-based connector assumptions prevent treating FARE as a drop-in replacement for every compact VLM.
- Recommendation for this thesis: Use an encoder-compatible published baseline, or justify and validate any connector change.
- Evidence locator: Section 3.3; Section 4; Tables 1-4
- Reading depth: Full text available; focused methods/results/limitations passages checked. Not a line-by-line proof audit or replication.

### R05 — Sim-CLIP: Unsupervised Siamese Adversarial Fine-Tuning for Robust and Semantically-Rich Vision-Language Models

- Authors: Md Zarif Hossain; Ahmed Imteaj
- Year / venue: 2024 preprint; retrieved revision 2026 — arXiv; peer-reviewed venue not verified
- Original source: [Sim-CLIP: Unsupervised Siamese Adversarial Fine-Tuning for Robust and Semantically-Rich Vision-Language Models](https://arxiv.org/abs/2407.14971)
- Role: Core — Robust representation; newly checked source for this focused review
- Dataset / model / method: Siamese CLIP fine-tuning aligns clean and adversarial views using cosine similarity and stop-gradients; OpenFlamingo/LLaVA on COCO, Flickr30k, VizWiz and OKVQA.
- Reported finding: Reports improved attacked caption/VQA performance relative to tested robust encoders; clean semantics are also evaluated.
- Limitations / research gaps: Review observation: generic caption/VQA improvements do not establish preservation of every safety-relevant traffic-sign attribute.
- Recommendation for this thesis: Compare task-specific sign errors rather than only overall caption similarity.
- Evidence locator: Method section; Table I; PDF pp.2-5
- Reading depth: Full text available; focused methods/results/limitations passages checked. Not a line-by-line proof audit or replication.

### R06 — Image Hijacks: Adversarial Images can Control Generative Models at Runtime

- Authors: Luke Bailey; Euan Ong; Stuart Russell; Scott Emmons
- Year / venue: 2024 — ICML 2024
- Original source: [Image Hijacks: Adversarial Images can Control Generative Models at Runtime](https://proceedings.mlr.press/v235/bailey24a.html)
- Role: Core — Pixel attack foundation; existing collection P03
- Dataset / model / method: Behaviour/Prompt Matching optimize images with frozen LLaVA; target-string, context leakage, jailbreak and disinformation; Alpaca instruction splits.
- Reported finding: Image perturbations and patches can induce specified generative behavior; noise/JPEG are not universal remedies.
- Limitations / research gaps: Authors: defense exploration preliminary and cross-model transfer limited in the reported tests.
- Recommendation for this thesis: Separate targeted behavior hijacking from ordinary sign misclassification; include direct and transfer attacks.
- Evidence locator: Sections 2-4.6; PDF pp.3-9
- Reading depth: Full text available; focused methods/results/limitations passages checked. Not a line-by-line proof audit or replication.

### R07 — Attention! Your Vision Language Model Could Be Maliciously Manipulated

- Authors: Xiaosen Wang; Shaokang Wang; Zhijin Ge; Yuyang Luo; Shudong Zhang
- Year / venue: 2025 — NeurIPS 2025; full text checked via author preprint
- Original source: [Attention! Your Vision Language Model Could Be Maliciously Manipulated](https://arxiv.org/abs/2505.19911)
- Role: Core — General pixel manipulation; existing collection P32
- Dataset / model / method: VMA optimizes bounded visual perturbations for eight manipulation objectives; LLaVA, Qwen2-VL, Phi3, DeepSeek-VL; COCO/MM-SafetyBench-derived triplets.
- Reported finding: Strong white-box manipulation is demonstrated; cross-architecture transfer is considerably weaker.
- Limitations / research gaps: Authors Section 7: transfer and longer target sequences remain difficult.
- Recommendation for this thesis: Do not call a model robust solely because an attack from another architecture fails.
- Evidence locator: Sections 3-7; Appendix E/Table 23
- Reading depth: Full text available; focused methods/results/limitations passages checked. Not a line-by-line proof audit or replication.

### R08 — Localize and Neutralize: Gradient-Guided Token Suppression Against Visual Prompt Injection Attack

- Authors: Dongpeng Zhang; Ke Ma; Yangbangyan Jiang; Gaozheng Pei; Longtao Huang; Qianqian Xu; Qingming Huang
- Year / venue: 2026 — ICML 2026; PMLR 306
- Original source: [Localize and Neutralize: Gradient-Guided Token Suppression Against Visual Prompt Injection Attack](https://proceedings.mlr.press/v306/zhang26ee.html)
- Role: Core — Token defense; existing collection P23
- Dataset / model / method: GTM masks influential image embeddings using hidden-state gradients; Qwen2-VL-7B, Phi-3-Vision-4B, LLaVA1.5-7B; VMA/Image Hijacks, MM-Vet and HR-Bench.
- Reported finding: Appendix Table 10 reports HR accuracy 67.62 to 61.75; Table 11 includes nonzero adaptive ASR.
- Limitations / research gaps: Review observation: utility loss and adaptive attacks are already measured; absence of either is not a valid gap claim.
- Recommendation for this thesis: Test which sign digits/arrows are lost under masking and evaluate defense-aware attacks, rather than re-claiming the broad trade-off.
- Evidence locator: PDF pp.3-8; Appendix Tables 10-11 pp.20-21; local PDF title differs from publication title
- Reading depth: Full text available; focused methods/results/limitations passages checked. Not a line-by-line proof audit or replication.

### R09 — Visual Adversarial Attack on Vision-Language Models for Autonomous Driving

- Authors: Tianyuan Zhang; Lu Wang; Xinwei Zhang; Yitong Zhang; Boyi Jia; Siyuan Liang; Shengshan Hu; Qiang Fu; Aishan Liu; Xianglong Liu
- Year / venue: 2024 preprint; 2026 journal version — Machine Intelligence Research; DOI 10.1007/s11633-026-1667-4
- Original source: [Visual Adversarial Attack on Vision-Language Models for Autonomous Driving](https://arxiv.org/abs/2411.18275)
- Role: Core — Driving VLM pixel attack; existing collection P38
- Dataset / model / method: ADvLM optimizes shared visual perturbations across prompt paraphrases and selected temporal views; DriveLM, Dolphins and LMDrive; derived benchmarks and CARLA.
- Reported finding: Driving QA and closed-loop simulation vulnerabilities have already been demonstrated.
- Limitations / research gaps: Review observation: multi-view/temporal attack training is much larger in scope than a single-GPU static sign pilot.
- Recommendation for this thesis: Start with a sign-level perception task; reserve closed-loop validation for a later extension.
- Evidence locator: Sections 3-5; Tables 1-4; PDF pp.3-8
- Reading depth: Full text available; focused methods/results/limitations passages checked. Not a line-by-line proof audit or replication.

### R10 — Black-Box Adversarial Attack on Vision Language Models for Autonomous Driving

- Authors: Lu Wang; Tianyuan Zhang; Yang Qu; Siyuan Liang; Yuwei Chen; Aishan Liu; Xianglong Liu; Dacheng Tao
- Year / venue: 2025 — arXiv; peer-reviewed venue not verified
- Original source: [Black-Box Adversarial Attack on Vision Language Models for Autonomous Driving](https://arxiv.org/abs/2501.13563)
- Role: Core — Driving and sign attacks; existing collection P39
- Dataset / model / method: CAD perturbs images using surrogate decision-chain/risky-scene objectives; CADA includes scene QA and Obj-CADA traffic-sign QA.
- Reported finding: Obj-CADA evaluates sign meaning/actions; traffic-sign VLM attack evaluation already exists.
- Limitations / research gaps: Review observation: composite GPT scores are not exact sign-recognition accuracy; Section 6 uses clean-counterpart replacement as an oracle countermeasure.
- Recommendation for this thesis: Use ground-truth sign attributes and explicit denominators; verify dataset release/access before choosing it.
- Evidence locator: Sections 3-7; Table 7/PDF p.13
- Reading depth: Full text available; focused methods/results/limitations passages checked. Not a line-by-line proof audit or replication.

### R11 — NutVLM: A Self-Adaptive Defense Framework against Full-Dimension Attacks for Vision Language Models in Autonomous Driving

- Authors: Xiaoxu Peng; Dong Zhou; Jianwen Zhang; Guanghui Sun; Anh Tu Ngo; Anupam Chattopadhyay
- Year / venue: 2026 — arXiv; peer-reviewed venue not verified
- Original source: [NutVLM: A Self-Adaptive Defense Framework against Full-Dimension Attacks for Vision Language Models in Autonomous Driving](https://arxiv.org/abs/2602.13293)
- Role: Core — Driving VLM defense; existing collection P40
- Dataset / model / method: NutNet++ detects local/global attacks; localized grayscale masking or expert-guided prompt optimization; Dolphins and other VLMs; CADA, APRICOT, DAmageNet.
- Reported finding: Obj-CADA defense and scene utility already tested; Table VII D-Acc 71.89% describes attack detection, not sign recognition.
- Limitations / research gaps: Review observation: branch-specific utility effects and reported low throughput limit broad deployment claims; masking can lose context.
- Recommendation for this thesis: Compare sign-meaning recovery, clean utility and total runtime separately from detector AUC/F1.
- Evidence locator: Sections III-IV; Tables I-VII; PDF pp.3-10
- Reading depth: Full text available; focused methods/results/limitations passages checked. Not a line-by-line proof audit or replication.

### R12 — Fast and Lightweight Vision-Language Model for Adversarial Traffic Sign Detection

- Authors: Furkan Mumcu; Yasin Yilmaz
- Year / venue: 2024 — Electronics 13(11), 2172; DOI 10.3390/electronics13112172
- Original source: [Fast and Lightweight Vision-Language Model for Adversarial Traffic Sign Detection](https://www.mdpi.com/2079-9292/13/11/2172)
- Role: Core — Compact VLM detector; newly checked source for this focused review
- Dataset / model / method: ViLAS trains ResNet50 + DistilBERT to compare sign-image/class-text consistency with classifier predictions; GTSRB; FGSM, PGD, light and patch attacks.
- Reported finding: Reported mean attack-detection AUC 0.94; the same-ResNet50 PGD setting falls to AUC 0.13 in Table 3.
- Limitations / research gaps: Authors Section 6: GTSRB operating conditions/modalities limited. Review observation: transfer dependence does not establish resistance to an adaptive joint attacker.
- Recommendation for this thesis: Use ViLAS as important prior art; separate detection from correctly recovering the sign and test the complete system.
- Evidence locator: Sections 3-6; Table 3/PDF p.8; experimental settings p.6
- Reading depth: Full text available; focused methods/results/limitations passages checked. Not a line-by-line proof audit or replication.

### R13 — Toward Inherently Robust VLMs Against Visual Perception Attacks

- Authors: Pedram MohajerAnsari; Amir Salarpour; Michael Kühr; Siyu Huang; Mohammad Hamad; Habeeb Olufowobi; Sebastian Steinhorst; Bing Li; Mert D. Pesé
- Year / venue: 2026; first preprint 2025 — IEEE Intelligent Vehicles Symposium; DOI 10.1109/IV66570.2026.11624073
- Original source: [Toward Inherently Robust VLMs Against Visual Perception Attacks](https://arxiv.org/abs/2506.11472v3)
- Role: Core — VLM perception robustness; newly checked source for this focused review
- Dataset / model / method: V2LM fine-tunes six VLM families in Solo/Tandem modes for sign recognition, lane direction and vehicle detection; GTSRB and CARLA; shadow/DRP/RAUCA transfer threats.
- Reported finding: Fine-tuned VLMs outperform tested conventional DNNs on the evaluated attacks; MobileVLM is already included.
- Limitations / research gaps: Review observation: unseen transferred attacks are not the same as direct adaptive attacks on each VLM. Setup says GTSRB has 42 classes, whereas the original dataset reports 43; resolve before replication.
- Recommendation for this thesis: Audit the apparent robustness under a matched direct-attack protocol, preserving legitimate sign information.
- Evidence locator: Section IV/Table IV; Section V; PDF pp.4-7; venue verified via author institution TUM record
- Reading depth: Full text available; focused methods/results/limitations passages checked. Not a line-by-line proof audit or replication.

### R14 — Distilling Vision-Language Models for Robust Traffic Sign Perception in Autonomous Vehicles

- Authors: Pedram MohajerAnsari; Amir Salarpour; Mert D. Pesé
- Year / venue: 2026 — arXiv preprint
- Original source: [Distilling Vision-Language Models for Robust Traffic Sign Perception in Autonomous Vehicles](https://arxiv.org/abs/2608.08815v1)
- Role: Core — Language-guided robust classifier; newly checked source for this focused review
- Dataset / model / method: LAMDA uses NVILA-generated descriptions and frozen OpenCLIP name/description prototypes to train ResNet18/34, Swin-T, ViT-B/16 on GTSRB/LISA; auxiliary modules discarded at inference.
- Reported finding: Clean-only training improves tested transfer-attack conditions; inference is a vision classifier, not a deployed generative VLM.
- Limitations / research gaps: Authors Section VII explicitly leave adaptive gradient attacks with direct backbone access for future work; physical attacks were generated against fixed targets.
- Recommendation for this thesis: A feasible fallback thesis is reproducing LAMDA and evaluating the full trained classifier adaptively; do not equate this with inventing a new VLM.
- Evidence locator: Sections III-IV; Tables III-IV; Section VII/PDF p.7
- Reading depth: Full text available; focused methods/results/limitations passages checked. Not a line-by-line proof audit or replication.

### R15 — VISAT: Benchmarking Adversarial and Distribution Shift Robustness in Traffic Sign Recognition with Visual Attributes

- Authors: Simon Yu; Peilin Yu; Hongbo Zheng; Huajie Shao; Han Zhao; Lui Sha
- Year / venue: 2025 — arXiv; journal acceptance not verified
- Original source: [VISAT: Benchmarking Adversarial and Distribution Shift Robustness in Traffic Sign Recognition with Visual Attributes](https://arxiv.org/abs/2510.26833)
- Role: Core — Attribute robustness benchmark; newly checked source for this focused review
- Dataset / model / method: MTSD-derived 401-class crops with color/shape/symbol/text attributes; ResNet152 and ViT-B/32 base/multitask models; PGD, corruption and color-quantization tests.
- Reported finding: Attribute error correlations and spurious correlations are already investigated.
- Limitations / research gaps: Authors PDF p.9: classification only; class-level attributes; more attacks on shape/symbol/text and combined variations remain future work.
- Recommendation for this thesis: Use attribute-wise reporting as prior methodology; verify instance-level digits instead of assuming class-level labels preserve every sign number.
- Evidence locator: Sections 3-4; Tables 1,4,6; Limitations/PDF p.9
- Reading depth: Full text available; focused methods/results/limitations passages checked. Not a line-by-line proof audit or replication.

### R16 — Benchmarking Recovery Methods for Adversarial Traffic Signs in Autonomous Driving

- Authors: Doreen Sebastian Sarwatt; Frank Kulwa; Huansheng Ning; Adamu Gaston Philipo; Xuanxia Yao; Jianguo Ding
- Year / venue: 2025 — IET Intelligent Transport Systems 19, e70115; DOI 10.1049/itr2.70115
- Original source: [Benchmarking Recovery Methods for Adversarial Traffic Signs in Autonomous Driving](https://ietresearch.onlinelibrary.wiley.com/doi/10.1049/itr2.70115)
- Role: Core — Sign recovery benchmark; newly checked source for this focused review
- Dataset / model / method: Seven recovery methods including PuVAE/VAE/GAN/DiffPure; TSRD, BTSC, GTSRB; five digital white-box attacks; recovery rate, SSIM, runtime and recovery-induced distance.
- Reported finding: Detection-versus-recovery and accuracy-latency trade-offs already have a traffic-sign benchmark.
- Limitations / research gaps: Authors Sections 6.1-6.2: digital-only evaluation, adaptive/composite pipeline and physical validation unresolved; regional bias. Review observation: a latency-derived distance proxy is not demonstrated real-vehicle safety.
- Recommendation for this thesis: Evaluate defense-aware end-to-end attacks and exact semantic errors; avoid treating visually plausible restoration as correct sign recovery.
- Evidence locator: Publisher full-text Sections 3-6, Tables 5-7; institutional PDF timed out
- Reading depth: Publisher HTML full text: Sections 3-6 and results/limitations inspected. Institutional PDF timed out.

### R17 — Towards Trustworthy Autonomous Vehicles with Vision-Language Models Under Targeted and Untargeted Adversarial Attacks

- Authors: Awal Ahmed Fime; Md Zarif Hossain; Saika Zaman; Abdur R Shahid; Ahmed Imteaj
- Year / venue: 2025 — CVPR 2025 TCV workshop; not main-conference CVPR
- Original source: [Towards Trustworthy Autonomous Vehicles with Vision-Language Models Under Targeted and Untargeted Adversarial Attacks](https://openaccess.thecvf.com/content/CVPR2025W/TCV/papers/Fime_Towards_Trustworthy_Autonomous_Vehicles_with_Vision-Language_Models_Under_Targeted_and_CVPRW_2025_paper.pdf)
- Role: Core — Robust encoders in driving; newly checked source for this focused review
- Dataset / model / method: Tests CLIP, TeCoA, FARE and Sim-CLIP in LLaVA; ROADWork/COVLA/LingoQA/nuScenes-QA; targeted and untargeted perturbations.
- Reported finding: Robust-encoder evaluation in driving already exists; the targeted subsection uses five selected ROADWork images.
- Limitations / research gaps: Review observation: small targeted sample and CIDEr-based descriptive scoring do not establish comprehensive sign-number/direction fidelity.
- Recommendation for this thesis: Use a larger held-out, sign-stratified test set with direct semantic labels; compare an existing robust baseline.
- Evidence locator: Sections 4.2-4.3; PDF p.7; Tables 1-3
- Reading depth: Full text available; focused methods/results/limitations passages checked. Not a line-by-line proof audit or replication.

### R18 — PhysPatch: A Physically Realizable and Transferable Adversarial Patch Attack for Multimodal Large Language Models-based Autonomous Driving Systems

- Authors: Qi Guo; Xiaojun Jia; Shanmin Pang; Simeng Qin; Lin Wang; Ju Jia; Yang Liu; Qing Guo
- Year / venue: 2026; preprint 2025 — AAAI 2026, 40(6), 4412-4420; DOI 10.1609/aaai.v40i6.42439
- Original source: [PhysPatch: A Physically Realizable and Transferable Adversarial Patch Attack for Multimodal Large Language Models-based Autonomous Driving Systems](https://arxiv.org/abs/2508.05167)
- Role: Core — Transferable driving patch; newly checked source for this focused review
- Dataset / model / method: Joint patch location/shape/content optimization with semantic mask initialization and local/global feature alignment; open/commercial/reasoning MLLMs in driving scenes.
- Reported finding: Small localized patches can steer target-aligned perception/planning outputs; the patch threat is already studied.
- Limitations / research gaps: Review observation: digital geometric plausibility is not sufficient evidence of deployment-wide physical transfer or vehicle safety.
- Recommendation for this thesis: Separate localized patches from small-norm full-image attacks; compare only within the same threat model.
- Evidence locator: Sections 3-4; Tables 1-2; author official repository confirms AAAI publication
- Reading depth: Full text available; focused methods/results/limitations passages checked. Not a line-by-line proof audit or replication.

### R19 — Are VLMs Ready for Autonomous Driving? An Empirical Study from the Reliability, Data, and Metric Perspectives

- Authors: Shaoyuan Xie; Lingdong Kong; Yuhao Dong; Chonghao Sima; Wenwei Zhang; Qi Alfred Chen; Ziwei Liu; Liang Pan
- Year / venue: 2025 — ICCV 2025
- Original source: [Are VLMs Ready for Autonomous Driving? An Empirical Study from the Reliability, Data, and Metric Perspectives](https://arxiv.org/abs/2501.04003)
- Role: Supporting — Driving evaluation controls; existing collection P41
- Dataset / model / method: DriveBench tests twelve VLMs on clean/corrupt/no-image conditions derived from DriveLM; task metrics and contextual judging.
- Reported finding: Some apparently good perception answers persist without images, exposing language-prior shortcuts.
- Limitations / research gaps: Authors Appendix E.2: limited dataset/model coverage and cost; action-model transfer not established.
- Recommendation for this thesis: Include no-image and shuffled-image controls; a corruption test alone is not a cybersecurity attack test.
- Evidence locator: Sections 3-4; Table 3; Appendix E.2
- Reading depth: Full text available; focused methods/results/limitations passages checked. Not a line-by-line proof audit or replication.

### R20 — Fine-Grained Evaluation of Large Vision-Language Models in Autonomous Driving

- Authors: Yue Li; Meng Tian; Zhenyu Lin; Jiangtong Zhu; Dechang Zhu; Haiqiang Liu; Yueyi Zhang; Zhiwei Xiong; Xinhai Zhao
- Year / venue: 2025 — ICCV 2025
- Original source: [Fine-Grained Evaluation of Large Vision-Language Models in Autonomous Driving](https://openaccess.thecvf.com/content/ICCV2025/html/Li_Fine-Grained_Evaluation_of_Large_Vision-Language_Models_in_Autonomous_Driving_ICCV_2025_paper.html)
- Role: Supporting — Fine-grained driving benchmark; existing collection P42
- Dataset / model / method: VLADBench covers five domains, eleven aspects and 29 tasks, including traffic knowledge/signs and relationships; about 12K closed-form QA.
- Reported finding: Task-level scores reveal failures hidden by aggregate scores; 4B models are already evaluated.
- Limitations / research gaps: Authors Section 5: perspective-view and training/sampling limitations. Review observation: no matched adversarial sign-meaning protocol is established by this paper.
- Recommendation for this thesis: Borrow fine-grained task definitions and objective scoring; do not claim small driving VLM evaluation is absent.
- Evidence locator: Tables 1,3; Section 5/PDF p.8
- Reading depth: Full text available; focused methods/results/limitations passages checked. Not a line-by-line proof audit or replication.

### R21 — Mapillary Vistas Validation for Fine-Grained Traffic Signs: A Benchmark Revealing Vision-Language Model Limitations

- Authors: Sparsh Garg; Abhishek Aich
- Year / venue: 2025 — ICCV 2025 DataCV workshop; not main-conference ICCV
- Original source: [Mapillary Vistas Validation for Fine-Grained Traffic Signs: A Benchmark Revealing Vision-Language Model Limitations](https://openaccess.thecvf.com/content/ICCV2025W/DataCV/papers/Garg_Mapillary_Vistas_Validation_for_Fine-Grained_Traffic_Signs_A_Benchmark_Revealing_ICCVW_2025_paper.pdf)
- Role: Core — Small VLM sign recognition; newly checked source for this focused review
- Dataset / model / method: MVV refines 2,000 Mapillary images into eleven sign labels; InternVL3/Gemma3, DINOv2 and classifiers; crop/full-scene/red-box/SAM prompting.
- Reported finding: Includes InternVL3 1B/2B; Table 3 shows strong prompt/size dependence and DINOv2 superiority in the evaluated sign task.
- Limitations / research gaps: Review observation: ordinary fine-grained relabeling, not adversarial defense; eleven broad labels do not score every speed-number/arrow detail.
- Recommendation for this thesis: Use as evidence that small-model sign recognition is established; validate clean performance before adding attacks.
- Evidence locator: Sections 3-5; Table 3/PDF p.6
- Reading depth: Full text available; focused methods/results/limitations passages checked. Not a line-by-line proof audit or replication.

### R22 — LingoQA: Visual Question Answering for Autonomous Driving

- Authors: Ana-Maria Marcu; Long Chen; Jan Hünermann; Alice Karnsund; Benoit Hanotte; Prajwal Chidananda; Saurabh Nair; Vijay Badrinarayanan; Alex Kendall; Jamie Shotton; Elahe Arani; Oleg Sinavski
- Year / venue: 2024 — ECCV 2024; DOI 10.1007/978-3-031-72980-5_15
- Original source: [LingoQA: Visual Question Answering for Autonomous Driving](https://arxiv.org/abs/2312.14115)
- Role: Supporting — Driving QA and answer evaluation; existing collection P44
- Dataset / model / method: Driving videos and roughly 419.9K training QA; Vicuna7B multimodal baseline; DeBERTa-based Lingo-Judge evaluation.
- Reported finding: A learned evaluator can track human factual judgments, but evaluator accuracy is distinct from a driving model score.
- Limitations / research gaps: Authors Section 6: short single-camera videos, evaluator-style limitations, no direct action/control evaluation.
- Recommendation for this thesis: Use as evaluation context; choose sign-specific ground truth rather than relying only on a language judge.
- Evidence locator: Sections 3-6; Table 4; PDF p.14
- Reading depth: Full text available; focused methods/results/limitations passages checked. Not a line-by-line proof audit or replication.

### R23 — Reading Between the Lanes: Text VideoQA on the Road

- Authors: George Tom; Minesh Mathew; Sergi Garcia-Bordils; Dimosthenis Karatzas; C. V. Jawahar
- Year / venue: 2023; retrieved revision 2025 — ICDAR 2023; DOI 10.1007/978-3-031-41731-3_9
- Original source: [Reading Between the Lanes: Text VideoQA on the Road](https://arxiv.org/abs/2307.03948)
- Role: Supporting — Road text and sign QA; newly checked source for this focused review
- Dataset / model / method: RoadTextVQA contains 3,222 videos/10,500 QA; M4C, SINGULARITY and GIT; text/sign questions, accuracy and ANLS.
- Reported finding: Reading road text remains difficult; Table 5 separates text/sign and answer-present conditions.
- Limitations / research gaps: Review observation: video questions cannot all be answered from an arbitrary single frame; no malicious-instruction labels are provided.
- Recommendation for this thesis: For a later road-scene extension, select answer-visible frames/questions and preserve video-level splits.
- Evidence locator: Section 3.2; Section 4; Tables 3-5/PDF pp.8-14
- Reading depth: Full text available; focused methods/results/limitations passages checked. Not a line-by-line proof audit or replication.

### R24 — The German Traffic Sign Recognition Benchmark: A Multi-class Classification Competition

- Authors: Johannes Stallkamp; Marc Schlipsing; Jan Salmen; Christian Igel
- Year / venue: 2011 — IJCNN 2011; DOI 10.1109/IJCNN.2011.6033395
- Original source: [The German Traffic Sign Recognition Benchmark: A Multi-class Classification Competition](https://www.ini.rub.de/upload/file/1470692848_f03494010c16c36bab9e/StallkampEtAl_GTSRB_IJCNN2011.pdf)
- Role: Foundation — Dataset foundation; newly checked source for this focused review
- Dataset / model / method: GTSRB provides over 50K sign images in 43 imbalanced classes; classification competition, grouped physical-sign image tracks and official splits.
- Reported finding: A practical labelled cropped-sign benchmark with related classes and appearance variation.
- Limitations / research gaps: Review observation: crops and class labels do not represent full-scene authority, arbitrary road text or closed-loop vehicle behavior.
- Recommendation for this thesis: Use official splits and prevent track leakage; report class-balanced accuracy and digit/arrow subclasses.
- Evidence locator: Sections III-V; PDF pp.2-5
- Reading depth: Full text available; focused methods/results/limitations passages checked. Not a line-by-line proof audit or replication.

### R25 — Qwen2.5-VL Technical Report

- Authors: Qwen Team; Shuai Bai et al.
- Year / venue: 2025 — Technical report; arXiv
- Original source: [Qwen2.5-VL Technical Report](https://arxiv.org/abs/2502.13923)
- Role: Supporting — Compact model candidate; newly checked source for this focused review
- Dataset / model / method: Dynamic-resolution ViT, MLP merger and Qwen2.5 decoder; 3B/7B/72B family; OCR, visual grounding, VQA and video evaluation.
- Reported finding: A 3B candidate is available; the report evaluates ordinary OCR/VQA ability, not universal adversarial robustness.
- Limitations / research gaps: Review observation: generic OCR scores cannot establish attacked traffic-sign accuracy; vision-token count affects memory.
- Recommendation for this thesis: Profile the exact 3B checkpoint/processor before selection; keep resolution and preprocessing controlled.
- Evidence locator: Section 2.1; Section 3.3; Table 5
- Reading depth: Full text available; focused methods/results/limitations passages checked. Not a line-by-line proof audit or replication.

### R26 — SmolVLM: Redefining Small and Efficient Multimodal Models

- Authors: Andrés Marafioti; Orr Zohar; Miquel Farré; Merve Noyan; Elie Bakouch; Pedro Cuenca; Cyril Zakka; Loubna Ben Allal; Anton Lozhkov; Nouamane Tazi; Vaibhav Srivastav; Joshua Lochner; Hugo Larcher; Mathieu Morlon; Lewis Tunstall; Leandro von Werra; Thomas Wolf
- Year / venue: 2025 — Technical report; arXiv; venue not verified
- Original source: [SmolVLM: Redefining Small and Efficient Multimodal Models](https://arxiv.org/abs/2504.05299)
- Role: Supporting — Compact model candidate; newly checked source for this focused review
- Dataset / model / method: SigLIP/SmolLM2 architecture, pixel-shuffle token compression; 256M/500M/about 2.2B variants; image/video benchmarks and memory/throughput profiling.
- Reported finding: Resource-efficient inference is demonstrated in reported setups; this does not imply equally cheap attack gradients or training.
- Limitations / research gaps: Review observation: small-token budgets may affect fine detail; the report does not validate security of road-sign meanings.
- Recommendation for this thesis: Begin feasibility profiling with a small exact checkpoint; measure total parameters, tokens, latency and gradient memory.
- Evidence locator: Sections 2,4; Figure 3; Section 4.4/PDF p.11
- Reading depth: Full text available; focused methods/results/limitations passages checked. Not a line-by-line proof audit or replication.

### R27 — Read or Ignore? A Unified Benchmark for Typographic-Attack Robustness and Text Recognition in Vision-Language Models

- Authors: Futa Waseda; Shojiro Yamabe; Daiki Shiono; Kento Sasaki; Tsubasa Takahashi
- Year / venue: 2026; first preprint 2025 — ECCV 2026; author venue record and conference accepted list
- Original source: [Read or Ignore? A Unified Benchmark for Typographic-Attack Robustness and Text Recognition in Vision-Language Models](https://arxiv.org/abs/2512.11899v2)
- Role: Boundary — Threat-boundary comparison; newly checked source for this focused review
- Dataset / model / method: RIO-Bench pairs object/text questions with clean/typographic attacks on matched scenes; RIO-RT balanced LoRA SFT; includes SmolVLM and additional compact Qwen tests.
- Reported finding: Preserving necessary text while ignoring distractors is already an explicit benchmark and training objective.
- Limitations / research gaps: Authors Section 7: task/threat and fixed training-budget coverage limited. Review observation: this is typography, not evidence that bounded pixel sign attacks are solved.
- Recommendation for this thesis: Keep as mandatory novelty check and utility-control inspiration; do not reuse its broad read-versus-ignore gap as new.
- Evidence locator: Sections 4.5,5,7; Table 3; corrected v2 data revision
- Reading depth: Full text available; focused methods/results/limitations passages checked. Not a line-by-line proof audit or replication.

### R28 — If You’re Waiting for a Sign… That Might Not Be It! Mitigating Trust Boundary Confusion from Visual Injections on Vision-Language Agentic Systems

- Authors: Jiamin Chang; Minhui Xue; Ruoxi Sun; Shuchao Pang; Salil S. Kanhere; Hammond Pearce
- Year / venue: 2026 — arXiv preprint; peer-reviewed venue not verified
- Original source: [If You’re Waiting for a Sign… That Might Not Be It! Mitigating Trust Boundary Confusion from Visual Injections on Vision-Language Agentic Systems](https://arxiv.org/abs/2604.19844v1)
- Role: Boundary — Instruction integrity comparison; newly checked source for this focused review
- Dataset / model / method: Observation-Judgment-Execution calls existing LVLMs; dual helpful/misleading instructions; image-editing/manipulation tasks and road case; structural and optimized pixel attacks.
- Reported finding: Helpful cue retention and malicious-goal rejection are already jointly studied, including a road case.
- Limitations / research gaps: Authors discussion: multi-call latency and further domain/attacker evaluation. Review observation: road illustration is not a broad closed-loop driving benchmark.
- Recommendation for this thesis: Separate semantic perception errors from unauthorized instruction following; do not label every altered pixel as prompt injection.
- Evidence locator: Sections IV-VI; Tables VI-VII; Figure 9; discussion
- Reading depth: Full text available; focused methods/results/limitations passages checked. Not a line-by-line proof audit or replication.

### R29 — SignReasoner: Compositional Reasoning for Complex Traffic Sign Understanding via Functional Structure Units

- Authors: Ruibin Wang; Zhenyu Lin; Xinhai Zhao
- Year / venue: 2026 — arXiv preprint; peer-reviewed venue not verified
- Original source: [SignReasoner: Compositional Reasoning for Complex Traffic Sign Understanding via Functional Structure Units](https://arxiv.org/abs/2604.10436v1)
- Role: Core — Sign meaning and composition; newly checked source for this focused review
- Dataset / model / method: FSU structured decomposition, iterative caption-FSU distillation and GRPO/TED rewards; Qwen2.5-VL7B/Pangu7B; TrafficSignEval benchmark.
- Reported finding: Structured sign semantics and compositional reasoning already have a dedicated method; a simple new structured-output prompt is insufficient novelty.
- Limitations / research gaps: Authors Section 4.5: cropped inputs and Chinese-sign restriction. Review observation: dedicated adaptive adversarial robustness is not established by its experiments.
- Recommendation for this thesis: Use structured fields as an evaluation idea; verify benchmark availability and build independently checked labels before attack tests.
- Evidence locator: Sections 3-4; Section 4.5/PDF p.8; Appendix 7
- Reading depth: Full text available; focused methods/results/limitations passages checked. Not a line-by-line proof audit or replication.

### R30 — One Signature, Two Threats: Grammar Scored Cross-Channel Disagreement for Robust Traffic Sign Recognition

- Authors: Mirjalol Fayzullaev; Aziza Axmedova; Ryumduck Oh
- Year / venue: 2026 — Electronics 15(18),4216; DOI 10.3390/electronics15184216
- Original source: [One Signature, Two Threats: Grammar Scored Cross-Channel Disagreement for Robust Traffic Sign Recognition](https://www.mdpi.com/2079-9292/15/18/4216)
- Role: Core — Closest related classifier defense with verification cautions; newly checked source for this focused review
- Dataset / model / method: SAFER-Sign uses shape/color/glyph branches, grammar consistency, uncertainty and abstention; GTSRB/GTSRB-C; digital and EOT-simulated patches, including adaptive evaluation.
- Reported finding: Cue-wise defenses, corruption-plus-attack evaluation and selective prediction already appear together in a traffic-sign method.
- Limitations / research gaps: Paper p.16: patches simulated, not printed. Independent caution: displayed ASR_accepted expression on p.16 appears inconsistent with its verbal definition; code/numeric reproduction not checked.
- Recommendation for this thesis: Treat as related prior art, not validated ground truth; do not propose cue disagreement or abstention alone as a new contribution.
- Evidence locator: Sections 4-5; Table 2; Table 12; PDF pp.14-18,28
- Reading depth: Full text available; focused methods/results/limitations passages checked. Not a line-by-line proof audit or replication.

## Selection and quality record

৩৩টি মূল candidate থেকে ৩০টি এই synthesis-এ রাখা হয়েছে। DARTS (2018) read/screened, কিন্তু একই foundation-এ RP2 থাকায় সীমিত জায়গায় বাদ; DriveLM read/screened, কিন্তু বর্তমান sign-specific সিদ্ধান্তে বেশি সরাসরি MVV/SignReasoner রাখা হয়েছে; AD² read/screened, কিন্তু CARLA end-to-end detector বর্তমান crop-level VLM pilot-এর বাইরে। এগুলো খারাপ paper বলে বাদ নয়। PhysPatch-এর 2025 preprint ও 2026 publication একই study হিসেবে একবার গণনা হয়েছে।

R30 খুব প্রাসঙ্গিক হলেও তার numerical claims স্বাধীনভাবে reproduced হয়নি এবং displayed metric-এ অসঙ্গতি দেখা যায়। একে উপেক্ষা করে gap দাবি করা হয়নি; একইভাবে এর ফলকে প্রতিষ্ঠিত benchmark truth ধরা হয়নি। Q1/A* ranking verified নয়, তাই ranking label বসানো হয়নি।

Self-audit: main direction supported with qualifications; novelty unresolved; no experiments performed. এই record-এর raw full-text evidence অস্থায়ী review working directory-তে সংরক্ষিত। Original project PDFs অপরিবর্তিত।