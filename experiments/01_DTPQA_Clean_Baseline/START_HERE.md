# প্রথম experiment — traffic-sign clean baseline

এই experiment-এর প্রশ্ন: **attack দেওয়ার আগে একটি ছোট VLM কোন traffic sign ঠিক চিনতে পারে, আর কোনটিতে ভুল করে?**

## এখন চালাবেন যেভাবে

1. [Google Colab](https://colab.research.google.com/) খুলুন → **Upload notebook** → এই folder-এর `01_DTPQA_Clean_Baseline_Colab.ipynb` বাছাই করুন।
2. **Runtime → Change runtime type → T4 GPU → Save**। Free GPU availability আপনার account-এর ওপর নির্ভর করে; paid resource প্রয়োজন নেই।
3. **Runtime → Run all**। Notebook official sources থেকে model ও নির্বাচিত ৫০টি image download করবে। কোনো API key লাগবে না। Model download কয়েক GB; runtime বন্ধ করলে আবার download লাগতে পারে।
4. Image download fail করলে বাঁ পাশের **Files → Upload** দিয়ে `DTPQA_Pilot50_Data.zip` upload করুন। তারপর data cell থেকে চালান। ZIP extract করার প্রয়োজন নেই।
5. শেষ cell results ZIP download করবে। সেটি সংরক্ষণ করে এই chat-এ দিন—তারপর actual predictions ও failures বিশ্লেষণ করব।

Kaggle ব্যবহার করলে GPU এবং Internet enable করুন। Notebook প্রথম GPU ব্যবহার করে; দুই GPU একত্রে ব্যবহার করে না। ফল `/kaggle/working/dtpqa_baseline/`-এ থাকবে।

## কী করা হচ্ছে

| বিষয় | Fixed setting |
|---|---|
| Model | Qwen/Qwen2-VL-2B-Instruct, pretrained, no training |
| Model revision | 895c3a49bc3fa70a340399125c650a463535e71c |
| Dataset | DTPQA v2, DTP-Synthetic, category 6 |
| Pilot | Official 250 annotated sign images থেকে 50 |
| Classes | Stop; Speed limit (30), (40), (60), (90); প্রতিটিতে 10 ছবি |
| Distances | 10, 20, 30, 40, 50 m; প্রতিটিতে 10 ছবি |
| Input | Original 1920 × 1080 JPEG; processor resize cap explicitly logged |
| Processor | min_pixels = 3,136; max_pixels = 1,003,520; actual image grid saved |
| Prediction | Fixed five-choice label prompt; greedy decoding; batch 1; FP16; SDPA |
| Libraries | Transformers 4.57.1; Accelerate 1.11.0; runtime environment exported |
| Attack | এই প্রথম run-এ নেই |

Selection seed 20261108; প্রতি class থেকে দুটি consecutive five-distance block নেওয়া হয়েছে। Annotation IDs, original labels, weather, town, precise distances, URLs ও checksums notebook/data ZIP-এর manifest-এ আছে। Model predictions দেখে sample বাছাই করা হয়নি।

**সতর্ক ব্যাখ্যা:** block ID প্রকৃত physical-sign/scene ID নয়। একাধিক block একই sign/location দেখাতে পারে। তাই এই ৫০ ছবিকে ৫০ independent scene ভাববেন না এবং block ID দিয়ে train/test split করবেন না। Weather ও town-এর ফল generalize করার মতো sample এই pilot-এ নেই।

## ফল কীভাবে বুঝবেন

- `summary.json`: প্রথমে `complete`, `attempted`, `generation_errors`, `invalid_outputs` দেখুন।
- `accuracy_all_planned`: সঠিক label ÷ 50। Generation error, invalid response ও unattempted sample numerator বাড়াবে না। Partial run-কে completed result বলবেন না।
- `accuracy_generated_only`: শুধু generated answers-এর secondary score; errors ও coverage ছাড়া একে headline accuracy করবেন না।
- `predictions.csv` / `results.jsonl`: সঠিক label, raw model response, parsed prediction, distance, weather, latency ও memory।
- `run_config.json` / `environment.txt`: exact settings ও package versions।

Scoring case/whitespace এবং শেষে period normalise করে **সম্পূর্ণ label** মেলায়। “Not Stop”, “Stop or Speed limit (30)” বা explanation-সহ উত্তর keyword match দিয়ে correct করা হয় না। তাই invalid outputs বেশি হলে prompt-following ও sign perception আলাদা করে raw answers audit করতে হবে। এই forced-choice score paper-এর free-form/semantic-adjudicated score-এর সমান ধরে তুলনা করা যাবে না।

Latency শুধু warmed generation-এর সময়; image processing, transfer, model load/download বাদ। Memory হলো PyTorch peak allocated/reserved memory, পুরো machine-এর মোট GPU usage নয়। Runtime error হলে ফল রেখে থামে; resolution silently কমায় না। Setting বদলালে নতুন run folder হয়। Runtime storage স্থায়ী নয়—results ZIP download রাখুন।

## যাচাইয়ের বর্তমান অবস্থা

**8 November 2026 — local checks passed:**

- Notebook-এর 8টি code cell syntax/compile check পাস করেছে।
- 50টি selected row official annotations-এর সঙ্গে মিলেছে।
- 50টি original JPEG-এর official SHA-256, image decoding ও dimensions যাচাই হয়েছে।
- Notebook-এর actual data cell accompanying ZIP থেকে চালিয়ে যাচাই হয়েছে।
- Valid/invalid answer parsing, partial runs, error denominator, class/distance totals, duplicate/unknown IDs ও corrupted-file detection পরীক্ষা হয়েছে।
- নির্বাচিত 10টি nearest-distance view visually inspected; এগুলোর labels ছবির সঙ্গে সামঞ্জস্যপূর্ণ। সব ছবির human annotation re-audit করা হয়নি।

**GPU inference এখনো চালানো হয়নি।** এই session-এর browser controller চালু হয়নি এবং local Python-এ ML/CUDA runtime নেই। Model-loading/generation অংশ remote GPU-তে এখনো untested; package বা GPU error হলে সেই output দিন। কোনো model prediction বা accuracy বানানো হয়নি। Scoring tests-এর artificial bookkeeping records experiment results হিসেবে রাখা হয়নি।

## এরপর গবেষণার কাজ

1. প্রথম run-এর raw responses audit করে clean-correct, clean-wrong এবং invalid responses আলাদা করুন।
2. একই fixed inputs ও settings-এ controlled adversarial condition যোগ করুন। Attack-induced failure rate-এর denominator হবে clean-correct eligible cases; overall attacked accuracy-ও আলাদাভাবে report করুন।
3. Failure পাওয়া গেলে matched controls দিয়ে vision encoder/projector/language component-এর diagnosis পরিকল্পনা করুন। Attention picture একাই causal evidence নয়।

এই clean pilot থেকে attack success, defense effectiveness, physical driving safety বা novelty দাবি করা যাবে না। এটি thesis experiment-এর প্রথম ভিত্তি।

## Official sources ও attribution

- [DTPQA v2 — Mendeley Data](https://data.mendeley.com/datasets/9rj4kyrx9k/2), DOI: **10.17632/9rj4kyrx9k.2**; official annotations ও original image checksums।
- [DTPQA authors' repository](https://github.com/D2ICE-Automotive-Research/DTPQA), বিশেষভাবে `dtp_synth/traffic_signs.py`; generation context।
- [Qwen2-VL-2B-Instruct official model card](https://huggingface.co/Qwen/Qwen2-VL-2B-Instruct); inference API ও image-resolution controls।
- [Transformers 4.57.1 release metadata](https://pypi.org/project/transformers/4.57.1/); pinned library version।

Dataset attribution: Theodoridis et al. (2026), Distance-Annotated Traffic Perception Question Answering (DTPQA), Mendeley Data, V2. Dataset page lists [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Original image bytes retained; only a subset and derived metadata are packaged. This pilot uses synthetic data only. Existing project papers/documents were not changed.
