---
title: "2026: A Year in Review"
date: 2026-12-23
summary: "A few things I built, learnt and experienced in 2026."
draft: false
image:
  preview_only: true
  alt_text: "Ayush Maheshwari beside the AQBENCH poster at NeurIPS in Sydney"
resources:
  - src: sydney-01-darling-harbour.png
    title: Darling Harbour in the evening light.
  - src: sydney-02-harbour-skyline.png
    title: Sydney skyline, the Opera House and Harbour Bridge.
  - src: sydney-03-koala.png
    title: A koala resting in a tree.
  - src: sydney-04-kangaroos.png
    title: Kangaroos taking a break in the shade.
---

As 2026 comes to an end, I wanted to write about a few things I worked on and learnt this year.

## Building AI at scale

At NVIDIA, I worked on distributed pretraining, mixture-of-experts models, low-precision computing and post-training with reinforcement learning. A highlight for me was contributing to [EKA-1](https://soket.ai/reports/eka-1-technical-report.pdf#page=21), an open-weight language model for Indian languages and English developed by Soket AI under the IndiaAI Mission.

I spent quite a bit of time benchmarking GPU clusters this year for training stability. We ran NCCL tests to check communication within and across nodes, and High Performance Linpack (HPL) to measure compute performance. In one case, it was the storage benchmark that helped us figure out why training was slow. We simply couldn't read the data fast enough to keep up with the training job.

Another issue I remember was resuming a training run on a larger cluster. We kept the global batch size the same and the loss was where we expected it to be when we loaded the checkpoint. It was only after the first parameter update that the loss shifted.


I’ve shared the [scripts, notebooks and slides](https://github.com/ayushbits/llm-development) from my sessions on benchmarking, data curation and distributed training. By December, 'llm-development' was my most-starred GitHub repository, with 23 stars and 9 forks.

## Teaching at IIT Kharagpur

This spring, I taught over 150 students as an adjunct faculty member at IIT Kharagpur. My part of the Deep Learning course covered the systems side of AI, from GPU architecture and profiling to parallelism and inference.

I realised while preparing the lectures that there were a few things I used regularly at work that I found difficult to explain from first principles. I learnt quite a bit in the process. I’ve put all [six lecture decks](https://github.com/ayushbits/large-scale-ai-lectures) on GitHub.

![Student ratings for lecture clarity and organisation, with 13 ratings of 4 and 10 ratings of 5](iit-kharagpur-feedback.webp)

*Of the 29 students who responded, 23 (79%) rated the clarity and organisation of the lectures 4 or 5 out of 5.*

## Research

### IndicParam

For [IndicParam](/publication/indicparam/), published at EMNLP, we curated over 13,000 multiple-choice questions in 11 low-resource Indian languages, including Bodo, Dogri, Maithili and Santali. We separated questions about grammar from those testing factual knowledge. We also tested whether models could match items across two lists or put a set of items in the correct order.

Of the 20 language models we evaluated, the best averaged **58% accuracy**. The [IndicParam dataset](https://huggingface.co/datasets/bharatgenai/IndicParam) has since crossed **2,400 downloads** on Hugging Face.

By December, IndicParam and three of our earlier datasets had reached **6,858 cumulative downloads** on Hugging Face.

- [ParamBench](https://huggingface.co/datasets/bharatgenai/ParamBench) has over 17,000 questions in Hindi across 21 subjects, from music to law.
- [Sāmayik](https://huggingface.co/datasets/acomquest/Saamayik) brings together around 53,000 pairs of English and Sanskrit sentences for machine translation.
- Our [Sanskrit OCR dataset](https://huggingface.co/datasets/acomquest/sanskrit-ocr-post-correction) pairs text extracted from scanned books with corrections made by Sanskrit experts.

### Pruning mixture-of-experts models

A mixture-of-experts model uses only a few experts for each token, yet keeping all the experts in memory is expensive. In our preprint [It Takes a MAESTRO To Prune Bad Experts](https://arxiv.org/abs/2607.08601), we used patterns in how tokens move between experts across layers to decide which experts to remove.

After we removed half the experts and fine-tuned GPT-OSS-20B, it retained **92.6% of its original performance** on average across our benchmarks.

### Thermal imaging

In our [WACV workshop paper](/publication/thermal-semantics-wacv/), we tested whether outlining the objects in a colour photograph would help a model generate a thermal image of the scene. The model that saw only the photograph often did as well as or better than the one that also received the outlines.

With [T-CLIP](/publication/t-clip/), published in TMLR, we started with a thermal image and asked how to match it to a description. We generated two kinds of captions, one for the scene as a whole and another for the heat signatures of individual objects. Training separate adapters for the two kinds of captions improved image and text retrieval across three thermal benchmarks.

### Air quality forecasting

One of the AI for Science projects I particularly enjoyed this year was [AQBENCH](/publication/aqbench/). Along with researchers at IIT Delhi, we evaluated 10 models on how well they could forecast air pollution up to seven days in advance, using simulations over the Indian subcontinent. 

What I found interesting was that some of the models with the lowest average error missed most of the instances when pollution levels crossed a critical threshold.

![Presenting AQBENCH poster at NeurIPS in Sydney](featured.jpg)

*Presenting [AQBENCH at NeurIPS](/talk/aqbench-poster-at-neurips-2026/) in Sydney on 8 December.*

I also got some time away from GPUs and code to explore Sydney’s beaches and coastal walks.

{{< photo-gallery pattern="sydney-*.png" >}}

## Talks and workshops

In July, I led a session on distributed training with NVIDIA Megatron at the first in-person [Frontier Bits](/talk/frontier-bits-distributed-llm-training-with-nvidia-megatron/) in Bengaluru. We walked through data preparation, pretraining and post-training, and discussed how tensor, pipeline, context and expert parallelism divide the work across GPUs.

![Speaking about NVIDIA Megatron at Frontier Bits in Bengaluru](frontier-bits-megatron.png)

*Frontier Bits, 29 July. Soket AI Labs hosted the session.*

In September, I spoke about AI research, innovation and talent development at [National AI Manthan 2.0](/talk/national-ai-manthan-2.0-at-csjmu-kanpur/) in Kanpur.

![Speaking at the podium during National AI Manthan 2.0 in Kanpur](ai-manthan-kanpur.png)

*National AI Manthan 2.0 at CSJMU Kanpur, 13 September.*

A few days after NeurIPS, I participated in the [Agentic AI Workshop at IIT Delhi](/talk/agentic-ai-workshop-2026-at-iit-delhi/). I spoke about the NVIDIA Nemotron family of models at the vLLM Inference Meetup on 14 December and moderated the panel *The Rise of Autonomous Agentic AI* two days later.

![On stage with the panellists at the Agentic AI Workshop at IIT Delhi](agentic-ai-iit-delhi.png)

*Moderating “The Rise of Autonomous Agentic AI” at IIT Delhi, 16 December.*

## Writing on AGI Quest

I continued writing about Indian language models, GPU architectures and inference on [AGI Quest](https://agiquest.substack.com/), my Substack newsletter. I also spent some time reading and writing about semiconductor manufacturing, particularly the lithography machines that ASML builds.

![AGI Quest articles on ASML’s lithography machines, NVIDIA’s NVLink Fusion and AI inference](agi-quest.webp)

## Reviewing and mentoring

I reviewed papers across ACL ARR (10), AAAI (6), NeurIPS Evaluations and Datasets (4), COLM (2) and the EMNLP and EACL Industry Tracks (6 combined).

I also continued meeting students and professionals through [Topmate](https://topmate.io/ayush_iitb) to discuss research and career decisions. One note I received in December was particularly encouraging.

![A December note on Topmate thanking me for being patient and helpful with research](topmate-certificate.webp)

## Temples of India 2.0

I’ve been working on temple search in my spare time for quite a few years now. Back in 2018, we [presented a paper at NAACL](https://aclanthology.org/N18-5010/) on figuring out when two websites were describing the same temple and when they were referring to different temples with the same name.

In December, we launched [Temples of India 2.0](https://templesofindia.org/). With over **six lakh temple listings**, the site lets you search by deity, city, state or temple name. We redesigned the website, updated the infrastructure and added a way to verify contributions from the community.

![Temples of India 2.0 with search fields for deity, city or state, and temple name](temples-of-india-v2.webp)

---

A few new projects are already taking shape for 2027, and I can’t wait to get started.

Thank you to everyone I worked with and learnt from this year.

Happy New Year!
