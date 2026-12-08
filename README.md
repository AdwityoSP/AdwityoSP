<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/header-light.svg">
  <img alt="Adwityo Sakti Purohita, machine learning engineer, pet lover, and founder of StreetVet, based in Bogor, Indonesia" src="assets/header-light.svg" width="100%">
</picture>

<p>
  <a href="https://www.linkedin.com/in/adwityosp/"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-adwityosp-0A66C2?style=flat-square&logo=linkedin&logoColor=white"></a>
  <a href="mailto:adwityosp@gmail.com"><img alt="Email" src="https://img.shields.io/badge/Email-adwityosp%40gmail.com-1E7F76?style=flat-square&logo=gmail&logoColor=white"></a>
  <a href="https://streetvet.id"><img alt="StreetVet" src="https://img.shields.io/badge/StreetVet-streetvet.id-12333D?style=flat-square&logo=rust&logoColor=white"></a>
  <a href="#for-animals-and-the-people-who-care-for-them"><img alt="Focus: animal welfare" src="https://img.shields.io/badge/Focus-%F0%9F%90%BE%20animal%20welfare-7A4E9E?style=flat-square"></a>
  <a href="#open-to-opportunities"><img alt="Open to work, volunteering and collaboration" src="https://img.shields.io/badge/Open%20to-work%2C%20volunteering%20and%20collaboration-B7791F?style=flat-square"></a>
</p>

I build LLM systems that read documents, answer questions with their sources, and hand
uncertain cases to a person. Then I measure them: test sets, LLM judges, and error analysis
before any number goes into a report. I have worked as a backend and data engineer since 2022.

I am also a pet lover, and animal welfare is where I spend most of my own time. I run
StreetVet, a set of web applications for stray animal rescue and veterinary clinics in
Indonesia, built for the vets, veterinary paramedics, rescuers, and owners who look after
animals every day.

```python
class Adwityo:
    role       = "Machine Learning Engineer, PT Link Net Tbk"
    founder_of = "StreetVet ID (Rust + Next.js for veterinary care)"
    location   = "Bogor, Indonesia (UTC+7)"
    builds     = ["RAG", "multi-agent assistants", "document extraction",
                  "vision-language pipelines", "AI monitoring on AWS"]
    research   = ["AI for veterinary medicine in Indonesian", "livestock feed and GIS"]
    languages  = {"Indonesian": "native", "English": "TOEFL prediction 587"}
    loves      = ["pets", "animal welfare"]
    builds_for = ["veterinarians", "veterinary paramedics", "clinic staff",
                  "animal rescuers", "pet owners", "veterinary students"]
    rule       = "Nothing is marked done without evidence."
```

## Now

- **Link Net.** Machine learning engineer since April 2026, building LLM systems and
  evaluating them.
- **StreetVet.** Four connected applications in production, plus an Indonesian AI scribe and a
  differential diagnosis helper that are still being evaluated.
- **IPB University.** Part-time research on where to grow livestock feed, now scaling from
  27 regencies and cities in West Java to all 514 in Indonesia.

## For animals and the people who care for them

Animals get better care when everyone around them has good tools: the person who finds a
stray on the street, the vet and the paramedic at the clinic, the pharmacy and the lab, and
the owner at home. My goal is software that small clinics and rescuers in Indonesia can use
in their own language, at low or no cost.

| Who | What I build for them |
| --- | --- |
| 🐕 Animal rescuers and the public | A site to report stray or injured animals ([streetvet.id](https://streetvet.id)) |
| 🩺 Veterinarians | SOAP records, Voice Scribe to draft notes from Indonesian speech, and DDx Helper for differential diagnoses |
| 🚑 Veterinary paramedics and nurses | Triage and patient records in the clinic ERP |
| 💊 Pharmacy and clinic staff | Pharmacy, finance, and payroll in the same ERP |
| 🔬 Veterinary laboratories | A laboratory service website for Inovet Bioscience Indonesia |
| 🎓 Veterinary students | Courses on [learning.streetvet.id](https://learning.streetvet.id), with a tutor that only quotes published material |
| 🏠 Pet owners | A portal for their pets ([portal.streetvet.id](https://portal.streetvet.id)) and websites for clinics such as Queen's Petcare and Clinic |
| 🐄 Livestock | Research at IPB University on feed, eggshell quality, and post-transport stress in buffalo |
| 🌏 Public health | Disease surveillance in the clinic ERP |

## StreetVet

StreetVet is four connected applications for veterinary care in Indonesia.

| Application | What it does | Live |
| --- | --- | --- |
| Public site | Report a stray or injured animal | [streetvet.id](https://streetvet.id) |
| Pet-owner portal | A portal for pet owners | [portal.streetvet.id](https://portal.streetvet.id) |
| Clinic ERP | SOAP records, triage, pharmacy, finance, payroll, disease surveillance | [erp.streetvet.id](https://erp.streetvet.id) |
| Learning platform | Courses, with a tutor that only quotes published material | [learning.streetvet.id](https://learning.streetvet.id) |

The learning tutor only quotes published material, because a student may not
notice an invented dose. In the ERP backend, **Voice Scribe** drafts SOAP notes from
Indonesian speech for a vet to review, and **DDx Helper** ranks differential diagnoses with
Bayesian likelihood ratios and flags red flags and contraindications. Both are implemented;
their evaluation is in progress, so I do not quote accuracy numbers yet.

## Career

```mermaid
timeline
    2018 : Informatics at Itenas, Bandung
    2021 : System Analyst intern, MSA Kargo
         : Android Engineer, Indofood
    2022 : Back End Engineer, Indomobil Group
         : S.Kom. with honors
    2023 : Founded StreetVet ID
    2025 : Data and AI Engineer, Insignia
         : Researcher, IPB University
    2026 : ML Engineer, Link Net
         : NovaSRE, third place
```

<details>
<summary><b>Data and AI Engineer, Insignia</b> (Jan 2025 – May 2026)</summary>

- **LLM assistants and dashboards**, from architecture to client adoption: Sido Muncul (sales),
  GYS (customer service), BSI, MDMedia for the Surakarta city government, LPS, and AoP Catering
  (forecasting).
- **Machine learning:** network anomaly detection and root-cause analysis with ensemble models
  for Telkom Infra; KYC entity resolution for the Rupa Rupa customer data platform (OpenSearch);
  an AI document proofreader for PLNE (Bedrock).
- **Data platforms:** Adhikarya warehouse, dashboards, and chatbot (Redshift, Power BI); DBC
  warehouse migration (Redshift, Glue); Rupa Rupa migration with change data capture
  (Kafka, Debezium).
- **LensClause**, an Insignia startup (May – Dec 2025): lead PIC for data science and machine
  learning; event extraction from legal documents with distributed OCR and LLMs
  (Bedrock, RabbitMQ).

</details>

<details>
<summary><b>Back End Engineer, Indomobil Group</b> (Dec 2022 – Jan 2025)</summary>

- Led the Sales and General modules when the DMS application moved from a C# ASP.NET monolith
  to microservices in FastAPI and Gin, with SQL Server, MongoDB, and Redis.
- Set up logging and monitoring (ELK, Prometheus, Grafana) and deployment (Docker, Ansible,
  Kubernetes), following the OWASP Top 10.
- Handled CI/CD, code reviews, and unit, integration, load, and stress tests (Pytest). Built the
  IES executive dashboard (Streamlit, Go Fiber) to replace a Power BI report.

</details>

<details>
<summary><b>Earlier roles</b> (2021 – 2022)</summary>

- **Android Engineer (contract), Indofood**, Dec 2021 – Dec 2022: maintained the Task Carding
  app (Kotlin, Jetpack Compose) with notifications, an approval dashboard, man-hour reports,
  and Google Play releases; developed LTMS, a logistics tracking app (Kotlin, SQL Server).
- **System Analyst (intern), MSA Kargo**, Jul – Dec 2021: extended a PHP and MySQL customs
  warehouse system (CEISA API); database design and documentation.

</details>

## Projects and awards

- 🥉 **NovaSRE** (June 2026): third place in the AWS × Datadog Generative AI Hackathon. I was lead
  tech of team Brainiacs and built an incident-response agent that asks a person before it acts
  (Bedrock, MCP).
- 🔥 **PeatGuard** (November 2026): a competition entry on preventing peatland fires with
  groundwater simulation and fire-vulnerability maps. Lead data scientist and web developer
  (FastAPI, DuckDB, Leaflet).
- 🐾 **Veterinary clients:** Artemis for ModernVet (knowledge center, automation, and a real user
  monitoring dashboard, now in use); a laboratory service website for Inovet Bioscience Indonesia
  (lead tech); a bilingual catalog and marketing website for Queen's Petcare and Clinic.

## Research and publications

At IPB University I lead the data work and writing on where to plant elephant grass for livestock
feed, and I help analyze eggshell quality with linear mixed models (Python, R) in a 64-hen feeding
trial. I also work on Croffle-Feed, a pineapple-waste feed additive against post-transport stress
in buffalo. My longer-term interest is a compact Indonesian model that understands clinical
veterinary language accurately on very little compute.

1. A. Z. Fauzan, M. F. Murtaqi, **A. S. Purohita**, L. Abdullah, and P. D. M. H. Karti.
   "Determination of Locations for the Development of Elephant Grass (*Pennisetum purpureum*)
   Varieties in West Java." *Agricultural Science Digest*, 2026.
   [doi:10.18805/ag.DF-811](https://doi.org/10.18805/ag.DF-811)
2. J. Pardede and **A. S. Purohita**. "The Advantage of Transfer Learning with Pre-Trained Model
   in CNN Towards CT-Scan Classification." *Khazanah Informatika*, 9(2), 2023.
   [doi:10.23917/khif.v9i2.19872](https://doi.org/10.23917/khif.v9i2.19872)
3. J. Pardede and **A. S. Purohita**. "Hyperparameter Search for CT-Scan Classification Using
   Hyperparameter Tuning in Pre-Trained Model CNN With MLP." *IEEE ICOSNIKOM*, 2022.
   [doi:10.1109/ICOSNIKOM56551.2022.10034878](https://doi.org/10.1109/ICOSNIKOM56551.2022.10034878)

## Interests

- **Animal welfare:** faster help for stray and injured animals, and better tools for the vets,
  veterinary paramedics, and volunteers who care for them.
- **AI for veterinary medicine in Indonesian:** clinical notes drafted from speech, data
  extracted from medical records with language models, and image analysis for pathology.
- **Small, accurate clinical models:** a compact Indonesian model that understands clinical
  veterinary language well while using as little compute as possible, so clinics can use
  well-tested tools at low or no cost.
- **Evaluating LLMs honestly:** test sets, LLM judges, human review, and knowing when a number
  is not good enough to report.
- **Monitoring and governing AI systems:** logging, audit trails, cost tracking, and security
  for AI in production.
- **Livestock and agriculture data:** feed, animal trials, and GIS for decisions about where and
  what to grow.

## Tools I use

<p>
  <img alt="Python, Go, Rust, TypeScript, Kotlin, R, FastAPI, Next.js, PyTorch, TensorFlow, scikit-learn, PostgreSQL, Redis, MongoDB, Kafka, Elasticsearch, AWS, Docker, Kubernetes, Ansible, Prometheus, Grafana, GitHub Actions, Linux" src="https://skillicons.dev/icons?i=py,go,rust,ts,kotlin,r,fastapi,nextjs,pytorch,tensorflow,sklearn,postgres,redis,mongodb,kafka,elasticsearch,aws,docker,kubernetes,ansible,prometheus,grafana,githubactions,linux&perline=12">
</p>

| Area | Tools |
| --- | --- |
| Machine learning and LLMs | PyTorch, TensorFlow, scikit-learn, CNNs, RAG, hybrid search, reranking, agents, MCP, LLM evaluation, vision-language models, OCR, Whisper, anomaly detection |
| Backend | Python (FastAPI), Go (Gin, Fiber), Rust (axum, sqlx), TypeScript (Next.js), SQL |
| Data | PostgreSQL, pgvector, OpenSearch, Qdrant, Redis, MongoDB, SQL Server, Kafka, Debezium, Redshift, Glue, ETL, GIS |
| Cloud and operations | AWS (Bedrock, SageMaker, Lambda, CloudWatch, CloudTrail), Docker, Kubernetes, Podman, CI/CD, Prometheus, Grafana, ELK |

## Certifications and education

<p>
  <img alt="AWS Certified AI Business Strategist, 2026" src="https://img.shields.io/badge/AWS-AI%20Business%20Strategist%202026-232F3E?style=flat-square&logo=amazonwebservices&logoColor=white">
  <img alt="AWS Certified Cloud Practitioner, 2026" src="https://img.shields.io/badge/AWS-Cloud%20Practitioner%202026-232F3E?style=flat-square&logo=amazonwebservices&logoColor=white">
  <img alt="AWS Certified AI Practitioner, 2025" src="https://img.shields.io/badge/AWS-AI%20Practitioner%202025-232F3E?style=flat-square&logo=amazonwebservices&logoColor=white">
  <img alt="Huawei HCIA, 2024" src="https://img.shields.io/badge/Huawei-HCIA%202024-C7000B?style=flat-square&logo=huawei&logoColor=white">
</p>

- **S.Kom. (Bachelor of Computer Science), Informatics**, Institut Teknologi Nasional (Itenas),
  Bandung, 2018 – 2022. GPA 3.79 / 4.00, with honors. Thesis: COVID-19 CT-scan classification
  with EfficientNetV2.
- **Training:** Cyber Security, SYNRGY Academy (2022–2023); Machine Learning, Digital Talent
  Scholarship (2022); Backend, BDev Program (2022); Android, Bangkit Academy (2021).

## How I work

- I decide how a result will be measured, and I report the bad runs along with the good ones.
- Uncertain outputs go to a person: manual review queues, approval steps, cited sources.
- I work with AI coding agents every day under a written evidence contract. Nothing is marked
  done without evidence.

## Open to opportunities

I am open to:

- **Work:** machine learning, AI, and backend engineering roles, full-time, contract, or
  freelance, remote or in Indonesia.
- **Volunteering:** animal shelters, rescue groups, veterinary clinics, animal welfare
  organizations, and veterinary or agricultural projects that need data or software help.
- **Research:** collaborations on veterinary AI, Indonesian language models, LLM evaluation,
  or livestock data.
- **Anything else:** speaking, mentoring, hackathons, or a conversation about an idea.

Email [adwityosp@gmail.com](mailto:adwityosp@gmail.com) or message me on
[LinkedIn](https://www.linkedin.com/in/adwityosp/).

## Activity

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/AdwityoSP/AdwityoSP/output/activity-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/AdwityoSP/AdwityoSP/output/activity-light.svg">
  <img alt="GitHub contributions in the last year, longest streak, and contributions per week" src="https://raw.githubusercontent.com/AdwityoSP/AdwityoSP/output/activity-light.svg" width="100%">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/AdwityoSP/AdwityoSP/output/snake-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/AdwityoSP/AdwityoSP/output/snake-light.svg">
  <img alt="A snake eating the contribution graph" src="https://raw.githubusercontent.com/AdwityoSP/AdwityoSP/output/snake-light.svg" width="100%">
</picture>

<sub>Both images are rebuilt every night by a GitHub Action in this repository. Most of my work
lives in private repositories, so the counts include private contributions without naming them.</sub>

---

<p>
  Work, volunteering, research, or just an idea to talk through: write to
  <a href="mailto:adwityosp@gmail.com">adwityosp@gmail.com</a> or message me on
  <a href="https://www.linkedin.com/in/adwityosp/">LinkedIn</a>.
  <img alt="Profile views" src="https://komarev.com/ghpvc/?username=AdwityoSP&style=flat-square&color=1E7F76&label=profile+views" align="right">
</p>
