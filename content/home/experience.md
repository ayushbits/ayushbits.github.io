---
# An instance of the Experience widget.
# Documentation: https://wowchemy.com/docs/page-builder/
widget: experience

# This file represents a page section.
headless: true

# Order that this section appears on the page.
weight: 40

title: Experience
subtitle:

# Date format for experience
#   Refer to https://wowchemy.com/docs/customization/#date-format
date_format: Jan 2006

# Experiences.
#   Add/remove as many `experience` items below as you like.
#   Required fields are `title`, `company`, and `date_start`.
#   Leave `date_end` empty if it's your current employer.
#   Begin multi-line descriptions with YAML's `|2-` multi-line prefix.
experience:
  - title: Senior Solutions Architect 
    company: NVIDIA
    company_url: 'https://nvidia.com'
    company_logo: nvidia
    location: Gurugram
    date_start: '2024-10-14'
    description: |2-
      I work with the NVIDIA AI Technology Center (NVAITC) India on pretraining and post-training multilingual and domain-specific foundation models.

      * Validate GPU infrastructure for LLM training and develop pretraining workflows with **NeMo Megatron Bridge**.
      * Curate training datasets with **NeMo Curator** and generate synthetic data with **NeMo Data Designer**.
      * Collaborate with academic and scientific teams on foundation models and AI for Science, including geospatial modeling and air quality forecasting.
      * Design scalable GPU infrastructure and deployment workflows for enterprise AI.
      * Mentor teams on model development and deployment.

  - title: Adjunct Faculty
    company: IIT Kharagpur
    company_url: 'https://www.iitkgp.ac.in'
    company_logo:
    location: Kharagpur
    date_start: '2026-01-01'
    date_end: '2026-05-01'
    description: |2-
      Delivered lectures in the Deep Learning course (Spring 2026) to a class of 150+ students,
      focusing on the systems perspective of large-scale AI development — covering training
      infrastructure, inference optimization, and deployment of deep learning models at scale.
      ([Slides](https://github.com/ayushbits/large-scale-ai-lectures))

  - title: Research Scientist
    company: Vizzhy Inc
    company_url: 'https://vizzhy.com'
    company_logo: 
    location: Bengaluru
    date_start: '2023-09-01'
    date_end: '2024-09-30'
    description: |2-
      * Led a five-person team building Indic LLMs from scratch.
      * Built data collection and processing pipelines for training and evaluation.
      * Trained the tokenizer, designed the training architecture, and pretrained models on an Intel Gaudi 2 cluster.
      * Post-trained models through instruction tuning and preference training.

  - title: Research Intern
    company: Adobe Research
    company_url: 'https://research.adobe.com'
    company_logo: adobe
    location: Bengaluru
    date_start: '2021-05-01'
    date_end: '2021-08-01'
    description: |2-
      Worked on prototyping new service for Adobe PDF in the legal domain
        Responsibilities include:
        * Modeling of the problem 
        * Designing, developing and prototyping using ML
        * Deployment and Demonstration

  - title: Project Engineer
    company: IIT Bombay
    company_url: 'https://www.iitb.ac.in/'
    company_logo: iitb
    location: Mumbai
    date_start: '2016-01-01'
    date_end: '2018-12-31'
    description: 'Develop software solutions for security agencies'

  - title: System Engineer
    company: Tata Consultancy Services
    company_url: 'https://www.tcs.com/'
    company_logo: tcs
    location: Mumbai
    date_start: '2011-10-01'
    date_end: '2013-07-31'
    description: ''

design:
  columns: '2'

design.background:
  color: 'green'
---
