# WBD MMM DevOps – Project Memory

**The single file to attach when starting a new chat.** AI chat sessions are lost when the VDI
closes; everything needed to continue (what is built, decisions, how we work, chat history, lessons
learned, next steps) is in this file.

Last updated: 4 Dec 2026 – **architecture is now v12 (final)** (`WBD_MMM_Architecture_12.pptx`); both infra
documents updated for v12 with only the v12 changes in **blue** (see **14.10**, read it first). Before that,
3 Dec 2026 – architecture v9 and the v9 document update (14.9). Before that, 30 Nov 2026 – service list document re-checked and **final, ready to share** (14.7). Before that,
27 Nov 2026 (late) – the **dev service list for infra** is `docs/requirements/updated_service list.docx`
(questionnaire updated to v8 + section 13 with 24 services and a blockers list; see **14.7**). Before that, 27 Nov 2026 – **architecture is now v8** (`WBD_MMM_Architecture_8.pptx`, only slide 1 changed:
SageMaker reads Databricks Gold Iceberg tables directly; no Parquet export, no refresh Step Functions /
EventBridge). The updated slide 1 list for infra (Databricks excluded), the 26 Nov audit and the gaps are in
**section 14** (read it first; section 13 is the v7 background). AWS CLI now via **gimme-aws-creds**, profile
`844560740667`. Before that, 25 Nov 2026 – **infra phase on v7** (`WBD_MMM_Architecture_7.pptx`): WBD infra is building the
dev account with its own IaC; we give them the resource list and verify read-only with the AWS CLI. Current
state, decisions and open items are in **section 13**. Before that, 17 Nov 2026 – requirement 6 (v6 architecture: `WBD_MMM_Architecture_6.pptx`, `devops_plan_6.txt`, `PROJECT_CONTEXT_6.md`) **implemented and validated offline** (see 1.0v6). Before that: requirement 5 (v5 architecture: `WBD_MMM_Architecture_5.pptx`,
`devops_plan_5.txt`, `PROJECT_CONTEXT_5.md`) **implemented, validated offline and pushed to `main`**
(v5 code commit "Implement requirement 5"; v5 docs `e722304` / `828733a`; v4 code `e2cac7b`).
Check the latest with `git log --oneline -5`.

---

## 0. Start a new chat

Attach **this file** (and, for a new requirement, the new requirement document), then paste:

> I'm continuing the WBD MMM DevOps project. Read the attached `Project_memory.md` first – it has
> everything: what is built, decisions, working rules, history and next steps. Project folder:
> `\\USE_EIS_NTPCFS1.tw.tweis.net\WMAD_Profiles\yn\Desktop\wbd_devops\wbd_devops_implmenetation_1`,
> GitHub https://github.com/Yashwanth-wbd/wbd-aws-devops (branch `main`). Follow the rules in section 3.
> Today I want to: <e.g. "commit and push the v3 changes", "review the attached requirement 4 – plan
> and architecture only, no code yet", or "fill the real dev values I have">.

If the tools are gone after a VDI reset, start with: *"reinstall the tools from section 4.1 and log in
to GitHub CLI"*.

At the end of every session ask the agent to **update this file** (sections 1, 6, 11 and 12 at least).

---

## 1. Project snapshot

| Item | Value |
|---|---|
| What | DevOps for the WBD Media-Mix-Modeling (MMM) platform: Terraform, ECS task definitions, GitHub Actions CI/CD, scripts, runbooks. App, data-engineering and model code belong to the WBD / EY teams – nothing app-side is in this repo. |
| Project folder (source of truth) | Since 12 Nov 2026: `C:\Users\yn\Desktop\wbd_devops\wbd_mmm_devops\wbd-aws-devops` (local disk, git clone of `main`). Earlier: `\\USE_EIS_NTPCFS1.tw.tweis.net\WMAD_Profiles\yn\Desktop\wbd_devops\wbd_devops_implmenetation_1` (note the spelling *implmenetation*) |
| GitHub repo | https://github.com/Yashwanth-wbd/wbd-aws-devops – branch `main`. Key commits: `89382f2` v2 implementation, `bf4a051` CI guards + shellcheck fix, `d52c7cf` review fixes (alarms, dashboards, backup, dry run, SHA pinning), `87f3b2f` docs (plan differences, slide service map, app team contract), `29ee523` access without admin, `35b8a47` ignore Office lock files, `63ba74c` client questions v2, **`59333f0` v3 implementation**, `1cfc547` v3 records, `d9ea5c7` / `252646f` v4 deck added then removed, **`e2cac7b` v4 implementation**, `987fe5e` / `8fe8f25` v4 from-scratch resource list + client questions (`_4_new`), `e722304` v5 requirement set, `828733a` v5 client questions, **v5 implementation** ("Implement requirement 5 (WBD_MMM_Architecture_5) …", 13 Nov 2026). Check the latest with `git log --oneline -5`. |
| GitHub login | `gh` CLI logged in as `Yashwanth-wbd` (keyring). After a VDI reset: `gh auth login --web --scopes repo,workflow` |
| Requirement documents (`docs/requirements/`) | **v5 (implemented, current):** `WBD_MMM_Architecture_5.pptx` (target architecture), `devops_plan_5.txt` (v4 → v5 delta, steps), `PROJECT_CONTEXT_5.md` (planning context + implementation status + where the build differs), `aws_resource_list_5.xlsx`, `wbd_mmm_ecs_final_5.docx`, `devops_5_client_question.xlsx` (100 inputs, 28 decisions; generator `tools/build_v5.py`, `--questions-only`). **v4 (history):** `WBD_MMM_Architecture_4.pptx` (target architecture), `devops_plan_4.txt` (v3 → v4 delta, steps), `PROJECT_CONTEXT_4.md` (planning context + implementation status), `aws_resource_list_4.xlsx`, `wbd_mmm_ecs_final_4.docx`, `devops_4_client_question.xlsx` (generator `tools/build_v4.py`). **v3 (history):** `wbd_Presentation_3.pptx` (v3 target architecture), `devops_plan_3.txt` (v3 plan + implementation status + where the build differs), `aws_resource_list_3.xlsx` (v3 resources per env + column H "v3 implementation" + `removed_vs_v2` and `decisions` sheets), `wbd_mmm_ecs_final_3.docx` (v3 design doc + implemented defaults), `PROJECT_CONTEXT_3.md` (v3 planning context, section 4a = where the build differs from the plan), **`devops_3_client_question.xlsx`** (what WBD must provide – section 7). v2 kept for history: `wbd_Presentation.pptx`, `devops_plan_2.txt`, `aws_resource_list_2.xlsx`, `wbd_mmm_ecs_final_2.docx`, `PROJECT_CONTEXT_2.md`, `devops_2_client_question.xlsx`. v1 inputs kept for history: `devops_plan_1.txt`, `devops_plan.txt`, `wbd_mmm_ecs_final.docx`, `aws_resource_list.xlsx`, `wbd_final.docx` (RFP, confidential), `wbd_0.docx`, `wbd_1.docx`. Generator scripts: `docs/requirements/tools/` |
| AWS accounts | Not provided yet: `wbd-mmm-dev`, `wbd-mmm-stage`, `wbd-mmm-prod` (placeholders `111111111111`, `222222222222`, `333333333333`) |
| Status | **v6 implemented with placeholder values and validated offline (17 Nov 2026); v5 pushed 13 Nov 2026.** Nothing applied to AWS. Real validation waits for client values, accounts and the app code. |

### 1.0v6 What v6 changed (vs v5, current)

`WBD_MMM_Architecture_6.pptx`, `devops_plan_6.txt`, `PROJECT_CONTEXT_6.md`. Everything in 1.0v5 stays except:

* **Internal application, private entry only.** Internal ALB (`internal = true`) in the private-app
  subnets, reached from the WBD network through the **Transit Gateway** (`enable_transit_gateway = true`
  everywhere). `alb_ingress_cidrs` = WBD ranges, no default, `0.0.0.0/0` rejected (test
  `rejects_public_entry`). Okta `authenticate-oidc` is the first listener action (user signs in with
  Okta, then the ALB routes); the ALB reaches Okta through NAT. App name = CNAME in WBD DNS from
  `dns_records_for_wbd`.
* **Removed:** modules `waf-regional` and `llm-gateway` (24 modules now), WAF log group, Route 53 record
  and the Route 53 Resolver option, private API Gateway + `execute-api` endpoint, proxy Lambda,
  `genai` SG, secrets `llm/<provider>`, variables `route53_zone_id`, `geo_allow_countries`, `waf_*`,
  `enable_resolver_forwarding` / `resolver_*`, `llm_providers`, `genai_reserved_concurrency`,
  `manage_apigw_account_logging_role`. (The optional Databricks PrivateLink private zone stays.)
* **One ECS cluster:** `ui`, `api` services plus the inference & optimization task (Model Summarizer,
  Optimizer, Simulation in one task per run) – no separate clusters.
* **GenAI on Amazon Bedrock:** the API task role calls Bedrock through the `bedrock-runtime` endpoint
  (endpoint policy = this account + approved models). `genai_model_ids` – first entry must be
  Anthropic (default); OpenAI / Google entries optional for experimentation. IAM `InvokeModel` /
  `InvokeModelWithResponseStream` with condition `bedrock:GuardrailIdentifier`, `ApplyGuardrail`.
  SSM `genai/model_id`, `genai/optional_model_ids`, `genai/guardrail`, optional
  `genai/inference_profile/<bu>` (`enable_genai_bu_inference_profiles`); optional invocation logging
  (`enable_bedrock_invocation_logging`); alarms `bedrock-invocation-errors`, `bedrock-throttles`,
  `bedrock-latency-p95`; permission boundary allows Bedrock in `genai_inference_regions`
  (cross-region inference profiles).
* **Deploy runner:** `deploy.yml` runs on `vars.DEPLOY_RUNNER` (self-hosted runner on the WBD network,
  needed for the smoke test against the internal ALB; default `ubuntu-latest`).

### 1.0v5 What v5 changed (vs v4)

Everything in 1.0 / 1.0a stays except the database path of the data platform and the additions below.

* **Gold → RDS through the results/data publisher.** Glue `export-rds` has no database access any
  more: it writes Parquet + `_manifest.json` to `lakehouse/rds-export/<bu>/<refresh_id>/`
  (`--output_uri`, `--RDS_EXPORT_PREFIX`; lifecycle `rds_export_retention_days` = 30). The publisher
  gets the event `reference_data` (state **PublishReferenceData** after GlueExports; a failure fails
  the refresh before training) and loads RDS as `mmm_app`. Removed: secret `rds/etl`, DB user
  `mmm_etl` (`db-bootstrap.py`, `ETL_SECRET_ID`), Glue `rds-db:connect`, `data_clients` SG on Glue,
  glue module variables `db_host` / `db_name` / `db_user` / `db_user_arn`.
* **SageMaker ML Lineage**: RegisterModel → **RecordLineage** (createContext
  `mmm-<env_short>-refresh-<refresh_id>`) → **RecordLineageArtifacts** (4 parallel createArtifact +
  addAssociation: raw export, reference data, training snapshot `ContributedTo`; model package
  `Produced`) → PublishModelResults. Errors → **LineageNotRecorded** (metric `MMM/Models`
  `LineageRecordFailed`, alarm `lineage-record-failed-<bu>`), refresh continues. Glue jobs write
  lineage table properties (`glue:UpdateTable`, contract in `data/README.md`).
* **Publisher sizing as variables**: `publisher_timeout_seconds` (120, max 900), `publisher_memory_mb` (512).
* **Optional CloudTrail S3 data-events trail** `mmm-<env_short>-data-events`
  (`enable_cloudtrail_data_events`, default false – the WBD org trail covers it;
  `cloudtrail_data_events_include_reads`: dev false = writes only, staging / prod true = reads + writes): single-region, log bucket `cloudtrail/`, KMS purpose
  `cloudtrail`, log file validation; log-bucket module input `cloudtrail_trail_arn`.
* **Dashboard** `data-pipeline`: reference rows published (app metric `ReferenceRowsPublished`) and
  lineage not recorded (monitoring input `data_business_units`).

### 1.0 v4 architecture in one paragraph

Front door, sign-in, API / UI, run queue and dispatcher are as in v3 (below). **Optimization**: the
browser uploads the user's input files with a presigned PUT (from the API) to the new **`uploads`**
bucket (`<bu>/runs/<run_id>/input/`, CORS only for the app URL, `uploads_retention_days`); the
dispatcher starts `mmm-<env>-optimization`, which reads the task-definition ARN from SSM
`/mmm/<env_short>/ecs/optimizer_task_definition` and runs **one ECS Fargate task per run**
(`mmm-<env>-optimizer`, image `mmm/optimizer`, `ecs:runTask.sync`, dedicated `optimizer` security
group; Model Summarizer → Optimizer → Simulation; `run_type` `optimize` or `forecast`), then the
results-publisher Lambda writes to RDS. **Data platform**: Databricks is only the source catalog. The
model-refresh state machine calls the **Databricks export Lambda** (Jobs API 2.2 `run-now` /
`runs/get`, OAuth M2M secret `databricks/export-sp`, job id per BU in SSM
`databricks/export_job_ids`); the WBD export job writes raw Parquet to
`landing/raw/databricks/<bu>/<refresh_id>/` through the **write-only** Unity Catalog role. Then
**Glue 5.0 Delta jobs** (`modules/glue`): bronze → silver (Glue Data Quality ruleset) → gold → in
parallel export-training (snapshot) and export-rds (v4: RDS via the proxy as `mmm_etl`; v5: Parquet for the publisher, 1.0v5) → SageMaker
training → evaluation → **RegisterModel** → **PublishModelResults** (publisher event
`model_results`: predictions, lift, evaluation to RDS). The model monitor runs the same export +
medallion with `purpose = monitor` and Glue export-monitor before the drift check. Governance and
GenAI unchanged.

### 1.0a What v4 changed (vs v3)

Removed: SageMaker Processing optimization job (role, `createProcessingJob.sync`, ECR
`mmm/sagemaker-optimizer`, SSM `images/sagemaker-optimizer`, `optimizer_instance_type`), the
EventBridge connection + Step Functions HTTP Tasks to Databricks, the Databricks write-back job and
states, `databricks_sp_client_id`, `databricks_refresh_job_id`, `databricks_writeback_job_id`,
`databricks.yml`, `data/databricks/`, `DATABRICKS_CLIENT_ID` / `setup-github.ps1 -DatabricksClientId`,
runbook `write-back-failed.md`. Added: modules **`glue`** and **`databricks-export`** (26 modules
now), ECS optimizer task + SSM task pointer + `ecs/<env>/optimizer.json`, buckets `uploads` and
`glue-assets`, secrets `databricks/export-sp` and `rds/etl` (DB user `mmm_etl`; both removed in v5), SSM
`databricks/export_job_ids`, Glue interface endpoint + `glue` / `databricks_export` / `optimizer`
security groups, alarms / events `optimizer-task-not-started`, `glue-job-failed`,
`glue-data-quality-failed`, `databricks-export-errors`, dashboard `data-pipeline`, workflow
`glue.yml`, GitHub variables `OPTIMIZER_TASK_FAMILY`, `OPTIMIZER_TASK_PARAM`, `UPLOADS_BUCKET`,
`GLUE_ASSETS_BUCKET`, runbooks `glue-job-failed.md`, `databricks-export-failed.md`. Variables added:
`optimizer_cpu` (4096), `optimizer_memory` (16384; prod 8192 / 32768), `optimizer_ephemeral_storage_gib`
(50), `uploads_retention_days` (90), `databricks_export_job_ids`, `glue_version` (5.0),
`glue_worker_type` (G.1X), `glue_number_of_workers` (2 / 5 / 10), `glue_job_timeout_minutes` (120),
`manage_glue_catalog_encryption` (true), `evaluation_instance_type` (ml.m5.xlarge),
`evaluation_max_runtime_seconds` (3600).

**Where the v4 build differs from the plan** (also in `PROJECT_CONTEXT_4.md`):

| Plan | Built | Why |
|---|---|---|
| Optimizer task in the shared `tasks` security group | Dedicated `optimizer` security group (443 to endpoints + S3 only; `data_clients` only if the app needs the DB) | Least privilege; the optimizer does not talk to RDS |
| … → PublishModelResults → RegisterModel | RegisterModel → PublishModelResults | The RDS rows carry the `model_package_arn` |
| Glue export-rds through the IAM-only proxy (user not specified) | v4: new secret `rds/etl` + DB user `mmm_etl`. **Superseded in v5**: Glue writes Parquet, the publisher loads RDS as `mmm_app` | v5 slide: Gold → RDS via the results/data publisher |
| `enable_uploads_malware_scan` | **Not implemented** (dropped) | Open question for WBD (GuardDuty Malware Protection for S3) |

**Deferred doc fixes (from the 12 Nov review of the `_4` docs – the user said "we will do it at
last"):** data lineage wording, the slide-1 Lambda label question, IAM Identity Center and the
SageMaker ENI in the docx, GenAI timing. Do these before (or with) the final v4 doc update.

### 1.1 v3 architecture in one paragraph (history; front door, API, queue, governance still true)

Planners sign in with **WBD Okta over OIDC directly at the ALB (`authenticate-oidc`)** behind a
**regional WAF** (no Cognito); until `okta_sign_in_enabled = true` the ALB answers 503. The ALB
routes `/` to the **`ui`** ECS service and `/api/*` to the **`api`** ECS service (Fargate). What-if
runs in the API; an optimization request goes to the **SQS run queue**
(`<prefix>-optimization-requests` + DLQ); the **run-dispatcher Lambda** starts at most
`max_concurrent_runs` (SSM, soft limit) **Step Functions executions** (`mmm-<env>-optimization`), each
starting a **SageMaker Processing job** (image `mmm/sagemaker-optimizer`, URI in SSM) and then the
**results-publisher Lambda**, which writes to **RDS PostgreSQL** (Multi-AZ in staging / prod) through
**RDS Proxy** (IAM auth). With the data platform, **EventBridge Scheduler / an `mmm.refresh` event**
starts `mmm-<env>-model-refresh`: Databricks job (features) → SageMaker training → evaluation →
**SageMaker Model Registry** (`PendingManualApproval`) → **Databricks write-back** (predictions, lift);
`model-governance.yml` checks thresholds and a WBD approver approves, which publishes the response
curves + drift baseline and writes `approval.json`. **`mmm-<env>-model-monitor`** (daily per BU, off
until the first baseline) scores drift, publishes `MMM/Models ModelDrift`, alarms, and requests a
refresh only with `auto_refresh_on_drift = true`. Release 2 GenAI: **private API Gateway LLM
gateway** → OpenAI / Anthropic / Google with **Bedrock Guardrails** (`ApplyGuardrail`).

### 1.2 What v3 changed (vs v2)

Removed: Cognito (module `cognito`, SSM `cognito/*`, API env `COGNITO_*`), Aurora Serverless v2
(module `aurora`, Aurora alarms / dashboard), runbook `cognito-idp-outage.md`, GitHub variable
`AURORA_CLUSTER_ID`, `states:StartExecution` on the API task role. Added: module `rds` (instance,
parameter group, subnet group, Proxy), module `run-queue` (queue, DLQ, dispatcher Lambda, alarms) +
stack file `run-queue.tf`, ALB `authenticate-oidc`, secret `okta/alb-client`, SSM `okta/issuer` and
`optimization/max_concurrent_runs`, KMS key `sqs`, SQS endpoint, write-back states, model-monitor
state machine + schedules + drift alarms, governance baseline + `approval.json`, GitHub variables
`DB_INSTANCE_ID`, `OPTIMIZATION_QUEUE_URL`, `SMOKE_CHECK_LOGIN`, runbooks `okta-outage`,
`write-back-failed`, `model-drift`. Where the build differs from the v3 plan: `PROJECT_CONTEXT_3.md` §4a.

### 1.2a What v2 removed (vs v1, history)

CloudFront (+ KVS, OAC, us-east-1 WAF/cert, origin-verify secret, S3 frontend bucket), RDS instance,
ElastiCache Valkey, SQS FIFO + DLQ, `whatif-worker` / `optimizer-worker` services, MWAA + data-trigger
Lambda + DAGs + `data.yml`, MLflow/Unity Catalog model aliases, `genai-gateway` ECS service and the
old `bedrock` module. Modules deleted: `rds`, `elasticache`, `sqs`, `edge`, `mwaa`, `data-trigger`,
`bedrock`. (v3 brought back an RDS instance and a standard SQS queue as new modules `rds`, `run-queue`.)

### 1.3 Where the build differs from the v2 plan (simpler default chosen; Cognito rows no longer apply in v3)

| Plan | Built |
|---|---|
| Buckets `outputs`, `sagemaker-staging` | Run evidence in the kept `results` bucket (`runs/<run_id>/`); no staging bucket |
| Cognito resource server + groups | Not built – RBAC from the Okta `groups` SAML attribute (`custom:groups`) |
| Publisher Lambda with DLQ | No DLQ – Step Functions invokes the `live` alias synchronously with retries; failures alarm |
| `sagemaker-image-ci` | `optimizer-ci`, `training-ci`, `publisher-ci` via `_python-service-ci` (`build_image` input) |
| LLM gateway: Lambda per provider + usage plans per BU | One proxy Lambda for all providers; stage throttling; per-BU token quotas enforced by the API |
| SageMaker / LLM budgets | Not built – account budget + Cost Anomaly Detection |
| Databricks customer-managed VPC | Not built – WBD workspace; PrivateLink optional (off) |
| `data-v*` tags for Databricks jobs | None – (v4) `glue.yml` uploads Glue scripts on merge to main (dev) or by dispatch |
| Databricks credentials secret | (v4) Secrets Manager `databricks/export-sp`, read only by the export Lambda |
| SageMaker endpoint, Studio, Synthetics, Chatbot, AI-log bucket | Not built |
| Cognito advanced security (threat protection) in prod | Not built – AWS threat protection does not apply to federated (Okta) sign-in; risk checks and MFA stay in Okta |
| Lambda publisher "DLQ not empty" alarm, separate SageMaker job alarm | Not needed – no DLQ (sync invoke); job failures fail the state machine (`-failed` alarm) |
| Availability < 99.5 % "business hours" | Hourly alarm over all hours (CloudWatch cannot limit an alarm to business hours) |
| SSM `/mmm/<env>/stepfunctions/{optimization_arn,model_refresh_arn}` | Not built – ARNs go to the API task env (`OPTIMIZATION_STATE_MACHINE_ARN`) and GitHub variables |
| SSM `/mmm/<env>/databricks/job_ids` | (v4) Built as `databricks/export_job_ids` (JSON map BU → job id) |
| SSM `/mmm/<env>/sagemaker/model_package_group/<bu>` | Not built – group name is `mmm-<env>-<bu>` (Terraform output `model_package_groups`); release pointers are `/mmm/<env>/images/sagemaker-training` and `/mmm/<env>/ecs/optimizer_task_definition` |
| Evaluation states baseline → channel lift → title adjustment | One evaluation Processing job (`evaluate` argument); the three stages are inside the data scientists' code |
| Optimizer reads the approved model from the registry | `model-governance.yml` publishes the approved curves to `models/curves/<bu>/` on approval; the optimizer reads that prefix |

### 1.4 Slide services (`wbd_Presentation.pptx`, still true for `wbd_Presentation_3.pptx` – Okta, RDS, SQS and the dispatcher Lambda are built) vs this repo

Every AWS service on both slides is created by Terraform (data platform and GenAI parts built but
off). **Not created by this repo:** ACM certificate (WBD issues it; `alb_certificate_arn`, expiry
alarm), CloudTrail (WBD organization trail; boundary denies stopping it), IAM Identity Center (WBD
baseline; break-glass alert only), Databricks compute in our VPC (WBD workspace; PrivateLink optional,
off), Bedrock-hosted models (only Bedrock Guardrails; models via API Gateway to OpenAI / Anthropic /
Google – Anthropic via Bedrock is an open question). The repo holds **DevOps code only** – no UI, API,
Databricks or model code.

---

## 2. Decisions taken (keep these unless the client says otherwise)

| Topic | Decision | Why / where documented |
|---|---|---|
| Container registry | **One ECR per environment**; CI pushes to dev ECR, promotion copies the same digest to staging (`vX.Y.Z-rcN`) and prod (`vX.Y.Z`) with `skopeo` | `README.md`, `docs/09` |
| Shared/tooling account | **Not built** | GitHub-hosted runners make it unnecessary. **Needs confirmation with WBD** |
| CI runners | GitHub-hosted (`ubuntu-latest`); the deploy job uses `DEPLOY_RUNNER` (self-hosted on the WBD network, v6) for the smoke test against the internal ALB | `docs/09` |
| Repository layout | Single repo (infra + pipelines + ecs + data hooks + docs) | |
| Account security baseline | CloudTrail, GuardDuty, Security Hub, Config, SCPs, … **owned by WBD, only verified** | `docs/01` |
| Terraform state lock | S3 native lock file (`use_lockfile = true`) | `infra/bootstrap/README.md` |
| Private entry (v6) | **Internal ALB only**, reached from WBD through the Transit Gateway; `alb_ingress_cidrs` = WBD ranges (no default, `0.0.0.0/0` rejected); no WAF, no Route 53, no API Gateway | `infra/modules/alb`, `frontdoor.tf` |
| Sign-in | **Okta OIDC at the ALB** (`authenticate-oidc`, scopes `openid profile email groups`), one Okta OIDC web app per env; client secret in `mmm/<env>/okta/alb-client` read by a Terraform data source (lands in the encrypted state); `okta_sign_in_enabled` switch, 503 until on; MFA in Okta; groups claim `groups` | `docs/04` |
| App DNS | WBD internal DNS adds the CNAME from `dns_records_for_wbd` (no Route 53) | `docs/01` |
| UI hosting | **`ui` ECS Fargate container** (`/healthz`), image `mmm/ui` | `ecs/dev/ui.json` |
| Database | **RDS PostgreSQL** 16.6 + RDS Proxy (IAM auth, TLS). dev `db.t4g.medium` Single-AZ 50 GiB, staging `db.r6g.large` Multi-AZ 100 GiB, prod `db.r6g.xlarge` Multi-AZ 200 GiB; gp3 + storage autoscaling; PITR 7 / 14 / 35 days; DB snapshot before prod migrations | `infra/modules/rds` |
| Cache / queue | No cache. **Standard SQS run queue + DLQ** (KMS key `sqs`; visibility 360 s, maxReceiveCount 10 → DLQ after ~60 min); dispatcher Lambda keeps running executions ≤ `max_concurrent_runs` (5 / 20 / 50, soft limit, SSM, change applies within a minute); requests older than `max_queue_wait_minutes` (30, allowed 5–50) are dropped with metric `ExpiredRunRequests`; `0` pauses new runs | `run-queue.tf`, `infra/modules/run-queue` |
| Optimization engine (v4) | API → SQS → dispatcher → Step Functions (execution name = `run_id`) → ECS Fargate task `mmm-<env>-optimizer` (`ecs:runTask.sync`, one per run, no service) → Lambda publisher (`live` alias). Input files: browser presigned PUT to `uploads/<bu>/runs/<run_id>/input/`; `run_type` `optimize` / `forecast` | `optimization.tf` |
| Release pointers | Optimizer: SSM `/mmm/<env_short>/ecs/optimizer_task_definition` = task-definition ARN with revision (seed `family:unset`); training: SSM `/mmm/<env_short>/images/sagemaker-training` = `<registry>/<repo>@<digest>`. Both written by `deploy.yml` (rollback = previous value); Terraform ignores the value | `optimization.tf`, `deploy.yml` |
| Sizes | Optimizer task 4 vCPU / 16 GiB (prod 8 / 32), 50 GiB ephemeral; `ml.m5.xlarge` evaluation / drift, `ml.m5.2xlarge` training; Glue `G.1X` × 2 / 5 / 10; no warm pools | `terraform.tfvars` |
| Autoscaling | CPU target tracking 60 % for api and ui (dev 1–2 / 1–2, stg 2–4 / 2–3, prd 3–10 / 2–6) | `ecs.tf` |
| Data orchestration (v4) | **No MWAA.** EventBridge Scheduler (per BU) + on-demand `mmm.refresh` event → Step Functions → **export Lambda** (Databricks Jobs API 2.2, OAuth M2M secret `databricks/export-sp`) → raw Parquet in `landing/raw/databricks/<bu>/<refresh_id>/` (write-only UC role) → **Glue** bronze → silver (Data Quality) → gold → export-training + export-rds (v5: Parquet to `lakehouse/rds-export/` → publisher `reference_data` → RDS) → train → evaluate → register → SageMaker ML Lineage | `data.tf`, `modules/glue`, `modules/databricks-export` |
| Model registry | **SageMaker Model Registry** per BU (`<prefix>-<bu>`); eval role can only reject; approve role (GitHub Environment `<env>-model-promotion`) approves, publishes curves to `models/curves/<bu>/` and the drift baseline to `models/baseline/<bu>/`, and writes `approval.json` next to `evaluation.json`; rollback re-approves the previous version (curves + baseline) | `docs/10` §7 |
| Model results (v4, replaces write-back) | After `RegisterModel`, `PublishModelResults` invokes the publisher with `model_results` (business_unit, refresh_id, model_package_arn, evaluation_uri) → predictions, lift, evaluation into RDS | `data.tf`, `data/README.md` |
| Drift monitor | `mmm-<env>-model-monitor`: export (`purpose=monitor`) → Glue medallion → Glue export-monitor → `CheckDrift` (training image, writes `drift.json` `{"score":0-1,"checks":{}}`) → metric `MMM/Models ModelDrift` → alarm `<prefix>-model-drift-<bu>`; threshold `drift.threshold` (0.2) in `data/model-thresholds.yaml`; daily schedule `mmm-<env_short>-drift-<bu>`, off until the first baseline; `auto_refresh_on_drift = false` (alert only) | `data.tf`, `docs/10` §3b |
| Data code (v4) | Glue job scripts `data/glue/jobs/<job>.py` (data engineers) uploaded by `glue.yml` to `glue-assets/scripts/` (seed script until then); Silver rules `data/glue/dq/silver.dqdl` (default `RowCount > 0`). The Databricks export job is WBD's, not in this repo | `docs/10` |
| GenAI (Release 2) | Built but **off** (`enable_genai = false`): API task → `bedrock-runtime` endpoint → Amazon Bedrock (Anthropic default, OpenAI / Google optional), guardrail required on every call | `docs/12` |
| Data platform | Built but **off** (`enable_data_platform = false`); per-BU KMS keys `s3-<bu>` come with it | `docs/10` |
| Splunk | CloudWatch primary; Firehose → Splunk built, off; token in `mmm/<env>/splunk/hec` | `docs/05` |
| Authorization | App RBAC by Okta group + PostgreSQL row-level security per BU | `docs/06` |
| Placeholders | Every placeholder has `# add actual value` on the line above | `README.md` |
| Naming / tags | `mmm-<env>-<component>`, env = `dev`/`stg`/`prd`; tags Application, Environment, Owner, BusinessUnit, DataClassification, ManagedBy, Component (CostCenter removed) | `README.md` |

---

## 3. How the user wants to work (keep to this)

1. **Plan first, code later.** New requirement: review → plan + architecture + open questions →
   the user verifies → only then implement. ("Don't add any code unless I verify.") The user wants
   the project complete *before* the client values arrive – placeholders + defaults, everything else done.
2. **DevOps only.** Never write api / ui / data-engineering / model code.
3. **Open points:** implement the **simpler, industry-standard default**, record it as an open
   question for WBD, keep going. If something is truly blocking, ask – the user provides it.
4. **Remove what a new requirement drops, add what it introduces** – no leftovers (modules,
   workflows, scripts, docs, ECS templates, tfvars).
5. **After implementing, update the requirement files** (`devops_plan_N.txt`, `PROJECT_CONTEXT_N.md`,
   `aws_resource_list_N.xlsx`, `wbd_mmm_ecs_final_N.docx`) and this file.
6. No secrets in Git, images or Terraform variables.
7. Terraform is applied by GitHub Actions through OIDC. Exceptions: the one-time state bootstrap and
   the **first apply** of each account – run from a laptop with SSO.
8. Edit only `infra/environments/dev/*.tf` and `ecs/dev/*.json`, then run
   `.\scripts\sync-environments.ps1` (also deletes staging/prod files that no longer exist in dev; CI
   fails if they differ). `terraform.tfvars`, `backend.tf` and `README.md` are per environment.
9. Every placeholder gets `# add actual value` on the line above.
10. Match the existing style and comment density.
11. **Commit / push only when asked** (pushes go to `main`; the user approves them in the approval card).
12. Answers in plain language; say clearly what is done and what is not.
13. When the user says "don't fix now, we will do it at last", keep a list of the deferred items
    (section 1.0a) and do them only when asked.

---

## 4. Local environment

### 4.1 Tools (no admin rights; installed under `C:\Users\yn\tools`)

Reinstall after a VDI reset: `powershell -ExecutionPolicy Bypass -File .\scripts\install-prereqs.ps1`
(uv and actionlint were added by hand: `pip install uv`; actionlint binary into `C:\Users\yn\tools\bin`).

| Tool | Version used |
|---|---|
| Terraform | 1.17.1 (providers: aws 5.100.0, archive 2.8.1, random 3.9.1) |
| AWS CLI | 2.39.3 |
| Git / GitHub CLI | 2.56 / 2.103.3 |
| jq / tflint / Trivy | 1.8.2 / 0.65.0 / 0.76.1 |
| Node / Python / uv | 22.23 / 3.12 / 0.13.7 |
| actionlint / Checkov | 1.7.12 / latest |
| shellcheck | via `uvx --from shellcheck-py shellcheck` (not installed) |
| Docker | **not installed** (CI builds images) |

PATH line for every new PowerShell window:

```powershell
$env:Path = [Environment]::GetEnvironmentVariable('Path','User') + ';' + [Environment]::GetEnvironmentVariable('Path','Machine')
```

### 4.2 Fast local copy (the network share is slow for Terraform/git)

```powershell
robocopy "\\USE_EIS_NTPCFS1.tw.tweis.net\WMAD_Profiles\yn\Desktop\wbd_devops\wbd_devops_implmenetation_1" C:\work\wbd /MIR /XD .terraform .venv
git config --global --add safe.directory '%(prefix)///USE_EIS_NTPCFS1.tw.tweis.net/WMAD_Profiles/yn/Desktop/wbd_devops/wbd_devops_implmenetation_1'
```

### 4.3 Offline validation commands

```powershell
cd infra; terraform fmt -check -recursive; cd ..
.\scripts\sync-environments.ps1 -Check                 # staging/prod = dev
.\scripts\validate-modules.ps1                          # each module validates
.\scripts\mock-plan.ps1 -Environment dev,staging,prod   # terraform test with mocked AWS (~7-12 min)
tflint --recursive --config "$PWD\.tflint.hcl"
.\scripts\checkov-scan.ps1 -Path .\infra
actionlint
uvx --from shellcheck-py shellcheck scripts/*.sh        # on an LF copy, see section 10
.\scripts\secret-scan.ps1
```

Mock-plan results on 13 Nov 2026, v5 (resources to add; v4 was 326 / 528, 341 / 545, 341 / 547;
"all features" now also turns on the CloudTrail data-events trail):

| Env | Default | All optional features on |
|---|---|---|
| dev | 326 | 533 |
| staging | 341 | 550 |
| prod | 341 | 552 |

Last run (13 Nov 2026, v5): fmt + validate clean, `sync-environments.ps1 -Check` clean, 26 modules
validate, tflint 0, Checkov 1459 passed / 0 failed, actionlint 0, secret scan clean. The model-refresh
state graph was checked by rendering `local.refresh_definition` from a plan in a temp copy (module
outputs replaced by literals). `python` / `uv` were not on PATH this session, so `db-bootstrap.py`
was not `py_compile`d (only lines removed).

Earlier run (12 Nov 2026, v4): fmt + validate clean, 26 modules validate (`validate-modules.ps1`,
~10 min), tflint 0 (`tflint --config .tflint.hcl --chdir infra`), Checkov 1432 passed / 0 failed
(accepted findings have a `#checkov:skip=<ID>:<reason>` comment), actionlint 0 (pass the files:
`actionlint (Get-ChildItem .github/workflows/*.yml).FullName`), `bash -n` on the scripts clean,
`py_compile` of the Lambda handlers and `db-bootstrap.py` clean. Python on this machine only through
`uv run --no-project python` – delete `__pycache__` folders afterwards (the Lambda zips include
the whole folder).

---

## 5. What is built

| Area | Content |
|---|---|
| Bootstrap | `infra/bootstrap`: state bucket (versioned, KMS, TLS-only), KMS key |
| Modules (`infra/modules`, 24; v6 removed waf-regional and llm-gateway) | kms, permission-boundary, iam-oidc, budgets, network, secrets, ecr, s3-bucket, log-bucket, rds, ecs-cluster, alb, ecs-service, step-functions, run-queue, sagemaker, lambda-function, monitoring, log-shipping, backup, databricks-access, **glue**, **databricks-export**, bedrock-guardrails (bold = new in v4). Each has a README |
| Stack files (`infra/environments/<env>`) | `main.tf` (KMS, IAM/OIDC, network, secrets, ECR, buckets incl. `uploads` + `glue-assets`, RDS), `frontdoor.tf` (Okta OIDC on the internal ALB), `ecs.tf` (api, ui, migrate, platform-check), `optimization.tf` (optimizer ECS task + role, SSM release pointers, publisher Lambda, optimization state machine), `run-queue.tf` (run queue, dispatcher, SSM run limit), `data.tf` (Databricks access + export Lambda, Glue, training side, model-refresh and model-monitor state machines, refresh + drift schedules, on-demand rule), `genai.tf`, `monitoring.tf`, `backup.tf`, `outputs.tf`, `variables.tf`, `tests/mock-plan.tftest.hcl` |
| ECS templates | `ecs/<env>/api.json`, `ui.json`, `migrate.json`, `optimizer.json` |
| Workflows | `api-ci`, `ui-ci`, `optimizer-ci` (`apps/optimizer` → `mmm/optimizer`), `training-ci`, `publisher-ci` (via `_python-service-ci`; skip while the app folder is absent), `deploy` (api, ui, optimizer task revision + SSM pointer, training, publisher; promotion, prod RDS snapshot (`DB_INSTANCE_ID`), migration, smoke (Okta redirect when `SMOKE_CHECK_LOGIN`), optimization dry run through the run queue in dev/staging (input in `uploads`), rollback of ECS + SSM pointers + Lambda alias; deploys only when the CI run's test job succeeded), `terraform` (+ `_terraform-apply`, drift skip when no role; also on `data/model-thresholds.yaml`), `glue` (Glue scripts to `glue-assets/scripts/`), `model-governance` (curves + baseline + `approval.json`), `repo-checks`. **All actions pinned to commit SHAs** (`@<sha> # vX.Y.Z`; Dependabot updates them) |
| Monitoring | Alarms: API 5xx, availability (hourly 99.5 %), UI/API healthy targets, RDS CPU / free storage / connections / read + write latency, run queue (`runs-oldest-request`, `runs-dlq-not-empty`, `runs-dispatcher-errors`, `runs-dispatcher-throttles`, `runs-expired-requests`), `model-drift-<bu>`, `model-monitor-failed`, what-if p95, optimization runtime max 10 min + standard p95 2 min (app metric), state machines failed + throttled, Lambda errors (incl. `databricks-export-errors`), cert expiry, model refresh overdue (7 days), `lineage-record-failed-<bu>` (v5), Bedrock invocation errors / throttles / latency p95, guardrail interventions, GenAI token quota 80 % per BU. Dashboards: platform, api-ui, optimization (+ run queue, optimizer tasks), rds, cost (+ training with drift, data-pipeline incl. reference rows published + lineage not recorded (v5), genai). Optional (v5) CloudTrail S3 data-events trail `mmm-<env_short>-data-events` (`enable_cloudtrail_data_events`). Events: ECS deploy failed / service error, `optimizer-task-not-started`, `glue-job-failed`, `glue-data-quality-failed`, GuardDuty High, break-glass, backup job failed, model package state |
| Backup | RDS instance (native PITR + AWS Backup) + `results`, `approved-worm`, `models`, and with the data platform `training-data`, `lakehouse` (lakehouse cost to confirm); `uploads` and `glue-assets` are not backed up (user input kept `uploads_retention_days`, Glue scripts are in Git) |
| Scripts | `smoke.sh` (health + Okta redirect when `SMOKE_CHECK_LOGIN`), `dry-run-optimization.sh` (input to `uploads`, request to the run queue; skipped while the optimizer pointer is `:unset`), `deploy-components.sh` (kind `task` for the optimizer), `lambda-release.sh`, `trigger-model-refresh.sh`, `platform-check.sh` (queue, RDS Proxy, release pointers), `model_governance.py` (SageMaker registry, thresholds incl. `drift`, baseline, `approval.json`), `promote-images.sh`, `ecs-deploy.sh`, `run-migration.sh`, `db-bootstrap.py` (`mmm_migrator`, `mmm_app`), `setup-github.ps1`, `sync-environments.ps1` (also `ecs/dev/*.json`), `mock-plan.ps1`, `validate-modules.ps1`, `checkov-scan.ps1 -Path infra`, `secret-scan.ps1` |
| Docs | `docs/00`–`13` and `docs/runbooks/` (deploy, rollback, scaling, optimization run failed incl. DLQ redrive and ECS task, model refresh failed, **glue job failed**, **databricks export failed**, model drift, Okta outage, DB restore (RDS), ECS task stuck, rotation incl. Okta secret and export SP, pipeline failure, model rollback, GenAI, security incident, break-glass); `data/README.md` = export, Glue (incl. `export-rds` Parquet + `_manifest.json`, lineage table properties), publisher `reference_data` / `model_results`, SageMaker lineage, evaluation and monitor contracts (v5) |
| Requirement doc tools | `docs/requirements/tools/` – `extract_pptx.py` (slide text + images), `extract.py` (v1 docx/xlsx dump), `build_v4.py` (generates `aws_resource_list_4.xlsx` – full v4 list per environment, 168 rows: 31 new, 36 changed, 101 kept from v1–v3, plus summary, v4-only detail of 45 new + 17 changed, 13 removed vs v3 – and `wbd_mmm_ecs_final_4.docx`; `build_v3.py`, `build_v2.py` / `check_v2.py` for history), `build_client_questions.py` (generates `devops_4_client_question.xlsx` – full v4 list: 65 inputs (20 new, 11 changed, 34 from v3), 21 decisions, 8 obsolete v3 questions on `removed_vs_v3`); README explains use |

v1 defects D1–D4 are fixed: Trivy `version:` on every trivy-action, drift job skips without role,
skopeo installed in `deploy.yml`, `github_org`/`github_repo` = `Yashwanth-wbd`/`wbd-aws-devops`.

---

## 6. Open issues and gaps

### 6.1 Open questions for WBD (implemented with the simpler industry-standard default)

| # | Question | Default implemented |
|---|---|---|
| Q1 | ALB reachable from the internet or only WBD ranges? Shield Advanced? | v6: internal only – internal ALB, WBD ranges through the Transit Gateway, Okta sign-in first; no WAF, no Shield Advanced |
| Q2 | Optimization runs at the same time; fairness between BUs; queue wait | Run queue, soft limit 5 / 20 / 50, order of arrival, 30 min wait; per-user limits app side |
| Q3 | GenAI models and data | v6: Amazon Bedrock in the account (Anthropic default; OpenAI / Google optional on Bedrock for experiments), `bedrock-runtime` endpoint, guardrail on every call; WBD approves the models |
| Q4 | Databricks workspace IP access list must allow the export Lambda (NAT IPs, `nat_public_ips` output) | Confirm with WBD Databricks; PrivateLink optional |
| Q5 | Okta: OIDC app per env, issuer, group names, logout with `client_id` | `groups` claim; names `mmm-bu-*` / `mmm-role-*` (docs/04, 06); Okta logout URL with `client_id` (to confirm) |
| Q6 | (v4) One Databricks service principal for the export Lambda ("Can manage run" on the export jobs only); no bundle deploy from GitHub | One SP in `databricks/export-sp` |
| Q7 | Okta client secret in the encrypted Terraform state | Accepted; read from Secrets Manager, state bucket KMS + restricted |
| Q8 | RDS sizes, Multi-AZ, read replica | As in section 2; no read replica; resize after the load test |
| Q9 | (v4) Model results in RDS: every registered version or only approved? | Every registered version, tagged with `model_package_arn`; approval status stays in the registry |
| Q10 | Drift definition, threshold, schedule, auto-retrain | Score 0–1, threshold 0.2, daily, alert only |
| Q11 | (v4) Malware scan of uploaded user files (GuardDuty Malware Protection for S3) | **Not built** (`enable_uploads_malware_scan` dropped); uploads limited to the app URL (CORS) and the API's presigned PUT |
| Q12 | (v4) Glue catalog encryption is an account-wide setting – does WBD manage it? | `manage_glue_catalog_encryption = true` (this stack sets it) |
| Q13 | (v4) Optimizer task size and Fargate vCPU quota for `max_concurrent_runs` | 4 vCPU / 16 GiB (prod 8 / 32); quota request with WBD Cloud |
| Q14 | (v4) Lake Formation for the Glue catalog | Not built – IAM only (Glue role scoped to the stack's databases) |

### 6.2 Gaps (still open)

CODEOWNERS (needs team names), DAST (ZAP), SBOM (Syft), image signing (cosign), dev cost
scale-down, performance tests, post-deploy integration tests beyond the dry run, Synthetics canary,
business-continuity page, shared account decision.

App contract added on 5 Nov 2026 (the app teams must implement): `DRY_RUN` env in the optimizer
image and `dry_run` in the publisher event; metrics `OptimizeDurationMs` (`RunSize` standard/large,
from the publisher) and `GenAITokens` (`BusinessUnit`, from the API) – see `infra/modules/monitoring/README.md`.
Added in v3: the API sends run requests to `OPTIMIZATION_QUEUE_URL` (message contract in
`infra/modules/run-queue/README.md`) and validates Okta tokens against `OKTA_ISSUER`; the training image
writes `baseline/`, `predictions/`, `lift/` and has a `drift` entrypoint – contracts in `data/README.md`.
Added in v4: the API hands out presigned PUT URLs to `UPLOADS_BUCKET` (`<bu>/runs/<run_id>/input/`)
and sends `run_type`; the optimizer image reads `INPUT_S3_URI` / `CURVES_S3_URI`, writes
`OUTPUT_S3_URI`, exits non-zero on failure; the publisher handles `model_results`; the data engineers
write the Glue scripts (`data/glue/jobs/`: bronze, silver, gold, export-training, export-rds,
export-monitor) and the Silver DQ rules; WBD's export job accepts `business_unit`, `output_uri`,
`purpose`, `request_id` – contracts in `data/README.md`.

### 6.3 Not in this repo but needed before a real deployment works

- App code: `apps/api`, `apps/ui`, `apps/optimizer`, `apps/sagemaker-training`,
  `apps/results-publisher`, the Glue scripts `data/glue/jobs/`, and WBD's Databricks export job.
  Until then the CI jobs skip and there is nothing to deploy.
- Real values (section 7), issued ACM certificate, WBD DNS record, Okta OIDC apps (client ID + secret).
- Dependabot PRs open: #1 (10 GitHub Actions updates), #2 (2 Python updates in `scripts/`) – merge when green.

### 6.4 How the app teams plug in (same repo, own folders)

| Team | Folder | Pipeline | Must provide |
|---|---|---|---|
| Frontend | `apps/ui` | `ui-ci.yml` | Dockerfile (nginx, non-root), `/healthz` |
| Backend (API, LangGraph, QA dashboard) | `apps/api` | `api-ci.yml` | Dockerfile, `/api/health`, Alembic migrations, PostgreSQL RLS per BU, run row `QUEUED` + SQS message to the run queue, Okta token check (`OKTA_ISSUER`, ALB `x-amzn-oidc-data`), `GenAITokens` metric |
| Data science – optimizer | `apps/optimizer` | `optimizer-ci.yml` | ECS task image (command in `ecs/<env>/optimizer.json`): reads `INPUT_S3_URI` (uploads) + `CURVES_S3_URI`, writes `OUTPUT_S3_URI` (`results/runs/<run_id>/output/`), `RUN_TYPE` optimize / forecast, honours `DRY_RUN` |
| Data science – training / evaluation | `apps/sagemaker-training` | `training-ci.yml` | Training image + `evaluate` argument writing `evaluation.json`, `curves/`, `baseline/`, `predictions/`, `lift/`; `drift` entrypoint writing `drift.json`; real limits in `data/model-thresholds.yaml` |
| Results publisher | `apps/results-publisher` | `publisher-ci.yml` | Lambda writing to RDS PostgreSQL (via RDS Proxy): events `optimization_run` and `model_results`, honours `dry_run`, `OptimizeDurationMs` with `RunSize` |
| Data engineering | `data/glue/jobs/`, `data/glue/dq/` | `glue.yml` (scripts), `terraform.yml` (DQ ruleset) | Glue 5.0 Delta jobs bronze → silver (DQ) → gold → export-training (`training-data/<bu>/<refresh_id>/`), export-rds (Parquet + `_manifest.json` to `lakehouse/rds-export/<bu>/<refresh_id>/`), export-monitor (`lakehouse/monitoring/<bu>/<date>/`) |
| WBD Databricks | WBD workspace | WBD | Export job per BU writing Parquet to `landing/raw/databricks/<bu>/<id>/`; service principal for `databricks/export-sp`; UC storage credential + external location |

DevOps owns `infra/`, `ecs/`, `.github/`, `scripts/`, `docs/` (protect with CODEOWNERS once team names
are known). DevOps to-do with the teams: starter Dockerfile skeletons with health checks, dev access
(read-only permission set, logs, ECS Exec in dev), seed curves for the dry run, weekly cross-team sync
(env changes, quotas, cost), releases (main → dev, `-rc` → staging, `vX.Y.Z` → prod), model approvals,
runbooks / KT to WBD (Release 1 in 8 weeks, Release 2 and handover by week 16 – `wbd_final.docx`).

### 6.5 Working without AWS admin access (WBD VDI)

No admin and no access keys – IAM Identity Center (Okta + MFA) short-lived credentials, GitHub
Actions does the applies, WBD teams do the one-time admin steps. Details: `docs/02`, `docs/03`.

**Ask WBD Cloud Platform for (Okta group → permission set):** `DevOps` in dev and staging (scoped to
`mmm-*`, no Identity Center / Organizations / CloudTrail changes), prod read-only + time-limited
elevation per change ticket; `ReadOnly` everywhere; `SecurityAudit` in prod.

| Task | How without admin |
|---|---|
| AWS CLI login | `aws configure sso`, `aws sso login --profile wbd-mmm-dev` (temporary credentials) |
| Terraform | `fmt` / `validate` locally (no AWS); `plan` locally with `DevOps`; `apply` only by GitHub Actions (`gha-apply`), approvals in GitHub Environments |
| Bootstrap + GitHub OIDC provider + `gha-*` roles (needs IAM create) | Once per account: WBD Cloud runs `infra/bootstrap` + first apply, or gives time-limited elevation under a change ticket; afterwards the permission boundary limits the roles to `mmm-*` |
| Secret values | Not needed – RDS-managed DB password, apps read via task roles, owners fill their own secrets; ask for `PutSecretValue` on `mmm/<env>/*`, `GetSecretValue` in dev only |
| App URL / DNS / certificate | Output `dns_records_for_wbd` → WBD DNS team; ACM certificate issued by WBD, ARN into tfvars |
| Okta OIDC app | Output `okta_app_settings` → WBD Identity team → issuer + client ID (tfvars); they or DevOps put the client secret in `mmm/<env>/okta/alb-client` |
| Quotas, GuardDuty / CloudTrail / Config, Databricks admin, GitHub repo admin | Quota request (WBD Cloud approves); account baseline; WBD Databricks admins; repo admin for `setup-github.ps1` |
| External URLs (Okta, Splunk, Databricks) | Egress via NAT, allow-list / proxy by WBD network team; on the VDI set `NODE_EXTRA_CA_CERTS` / `REQUESTS_CA_BUNDLE` |
| Service-to-service access | Already in code: per-service IAM roles (API task, SageMaker, Step Functions, publisher) |

**Fallbacks if access is even smaller:** pipeline only (`ReadOnly` + PRs, GitHub Actions plans and
applies – preferred by security teams); a sandbox account; just-in-time elevation (e.g. AWS TEAM);
WBD runs the bootstrap while DevOps guides on a shared screen. One access request to WBD covering
all of the above – most items are already in `docs/01-client-inputs-tracker.md`.

---

## 7. Values to collect from the client and where they go

**Send to WBD:** `docs/requirements/devops_4_client_question.xlsx` – the full v4 list (replaces the
`_3` workbook): 65 inputs with dev / staging / prod columns, each tagged New in v4 (20: optimizer task
size + Fargate quota, uploads, Databricks export job / service principal / external location, Glue
sizing, quota, catalog encryption, Lake Formation, DQ rules, Gold tables for RDS, model results, GenAI
on every run), Changed by v4 (11) or From v3 (34: accounts, network, domain / Okta, GitHub, RDS,
operations, drift, GenAI keys), plus 21 decisions to confirm; the 8 v3 questions v4 made obsolete
(Databricks refresh / bundle service principals, refresh and write-back job IDs, ...) are on `removed_vs_v3`. Generated by `docs/requirements/tools/build_client_questions.py`; once WBD fills it in,
edit the workbook directly. Things DevOps creates (state bucket, KMS, roles, buckets, queue) are not in it.

Full list with owners: `docs/01-client-inputs-tracker.md`. Find every placeholder:
`git grep -n -A1 "add actual value"`. Edit each environment's `terraform.tfvars` separately.

| Area | tfvars / place |
|---|---|
| Accounts, region | `aws_account_id`, `aws_region`, `allowed_regions`, `dr_region`, `backend.tf`, `infra/bootstrap/<env>.tfvars` |
| Network | `vpc_cidr`, `availability_zone_ids`, `enable_nat_gateway`, `transit_gateway_id`, `transit_gateway_routes` (WBD ranges) |
| Private entry | `app_domain_name`, `alb_certificate_arn` (workload region, ISSUED), `alb_ingress_cidrs` (WBD ranges) |
| Sign-in | `okta_issuer`, `okta_client_id` (one Okta OIDC app per env; give WBD Okta `terraform output okta_app_settings`), `session_hours`; secret `mmm/<env>/okta/alb-client`, then `okta_sign_in_enabled = true` and re-run `setup-github.ps1` |
| Database | `rds_instance_class`, `rds_allocated_storage`, `rds_max_allocated_storage`, `rds_multi_az` (`rds_engine_version`) |
| Optimization | `optimizer_cpu`, `optimizer_memory`, `optimizer_ephemeral_storage_gib`, `optimizer_max_runtime_seconds`, `max_concurrent_runs`, `max_queue_wait_minutes`, `uploads_retention_days` |
| Data platform | `databricks_host`, `databricks_account_id`, `databricks_privatelink_service_name`, `databricks_export_job_ids`, `glue_worker_type`, `glue_number_of_workers`, `glue_job_timeout_minutes`, `manage_glue_catalog_encryption`, `training_instance_type`, `evaluation_instance_type`, `evaluation_max_runtime_seconds`, `model_refresh_schedule` / `_timezone`, `enable_model_refresh_schedule`, `model_monitor_schedule`, `enable_model_monitor_schedule` (after the first approval), `model_drift_threshold`, `auto_refresh_on_drift`, `training_data_retention_days`, `data/model-thresholds.yaml` (incl. `drift.threshold`), then `enable_data_platform = true` (UC role two-phase) |
| GenAI | `genai_model_ids` (Anthropic first), `genai_inference_regions`, `genai_token_quotas`, guardrail thresholds, `enable_genai_bu_inference_profiles`, `enable_bedrock_invocation_logging`, Bedrock model access in the account, then `enable_genai = true` |
| Monitoring, budgets, backup | `alert_emails`, `budget_alert_emails`, `monthly_budget_usd`, `splunk_hec_endpoint`, `approved_worm_lock_mode` (irreversible for COMPLIANCE), `approved_worm_retention_days`, prod `enable_vault_lock` / `enable_cross_region_copy` |
| GitHub | reviewer teams/users, model approvers, change-ticket pattern |

---

## 8. Secrets (never in Git – filled in AWS after the first apply)

| Secret / credential | Filled by | When |
|---|---|---|
| RDS admin password | RDS-managed, auto-rotated | automatic |
| `mmm/<env>/okta/alb-client` (`{"client_secret": "..."}`) | WBD Identity or DevOps (never by email) | before `okta_sign_in_enabled = true`; rotation in `docs/runbooks/rotation.md` |
| `mmm/<env>/rds/migrate`, `rds/proxy`, `api/db` | DB bootstrap task (`enable_db_bootstrap = true`, apply, run `terraform output -raw db_bootstrap_run_command`, set back to `false`) | before the first migration |
| `mmm/<env>/databricks/export-sp` (`{"client_id","client_secret"}`) | DevOps from the WBD Databricks admins (`put-secret-value`, docs/05) | data platform |
| `mmm/<env>/splunk/hec` | WBD Splunk team | before `enable_splunk_shipping = true` |
| `mmm/<env>/thirdparty/<vendor>` | WBD data owners | when the feed is used |
GitHub needs **no secrets** (OIDC). Details: `docs/05`.

---

## 9. GitHub configuration

- Environments: `dev` (no reviewers, `main` only), `staging` (EY delivery lead; `main`, `v*`),
  `prod` (WBD approvers, prevent self-review; `main`, `v*`), optional `<env>-model-promotion`
  (WBD model approvers, `main` only).
- **Environment variables** (`terraform output github_environment_variables`, set by `setup-github.ps1`):
  `AWS_REGION, AWS_DEPLOY_ROLE_ARN, ECR_PUSH_ROLE_ARN, TF_PLAN_ROLE_ARN, TF_APPLY_ROLE_ARN, ECR_REGISTRY,
  ECS_CLUSTER, APP_URL, APP_SUBNET_IDS, DATA_CLIENTS_SG_ID, DB_INSTANCE_ID, PUBLISHER_FUNCTION,
  OPTIMIZATION_STATE_MACHINE_ARN, OPTIMIZATION_QUEUE_URL, SMOKE_CHECK_LOGIN, SAGEMAKER_IMAGE_PARAM_PREFIX,
  OPTIMIZER_TASK_FAMILY, OPTIMIZER_TASK_PARAM`
  (+ `MODEL_REFRESH_STATE_MACHINE_ARN`, `GLUE_ASSETS_BUCKET` with the data platform);
  dev/staging also `UPLOADS_BUCKET, RESULTS_BUCKET, MODELS_BUCKET, DRY_RUN_BUSINESS_UNIT`
  (dry run); staging/prod also `SOURCE_ECR_READ_ROLE_ARN, SOURCE_ECR_REGISTRY`. Optional
  `SMOKE_BASE_URL`, `SMOKE_DRY_RUN`, `CHANGE_TICKET_PATTERN`. `SMOKE_CHECK_LOGIN` follows
  `okta_sign_in_enabled` – re-run `setup-github.ps1` after turning sign-in on.
- **Repository variables** (`github_repository_variables`): `AWS_REGION`, `TF_PLAN_ROLE_ARN_<ENV>`
  (+ `MODEL_EVAL_ROLE_ARN_<ENV>`, `MODEL_APPROVE_ROLE_ARN_<ENV>`, `MODELS_BUCKET_<ENV>` with the data platform).

```powershell
.\scripts\setup-github.ps1 -Repo Yashwanth-wbd/wbd-aws-devops -Environment dev
.\scripts\setup-github.ps1 -Repo Yashwanth-wbd/wbd-aws-devops -Environment staging -ReviewerTeams <ey-leads> `
  -SourceEcrReadRoleArn arn:aws:iam::<dev-acct>:role/mmm-dev-gha-ecr-read -SourceEcrRegistry <dev-acct>.dkr.ecr.<region>.amazonaws.com
.\scripts\setup-github.ps1 -Repo Yashwanth-wbd/wbd-aws-devops -Environment prod -ReviewerTeams <wbd-approvers> `
  -ModelApproverTeams <wbd-model-approvers> `
  -SourceEcrReadRoleArn arn:aws:iam::<stg-acct>:role/mmm-stg-gha-ecr-read -SourceEcrRegistry <stg-acct>.dkr.ecr.<region>.amazonaws.com
```

Note: team reviewers need an **organisation** repo; a personal repo can only use `-ReviewerUsers`.

---

## 10. Lessons learned / gotchas (save time next session)

| Topic | What to know |
|---|---|
| Network share | The UNC project path is slow; `Select-String` fails on it (use the editor search). Run shell commands from `C:\Users\yn` with absolute paths. For Terraform, tflint, Checkov use the local copy `C:\work\wbd` (section 4.2) |
| PATH | Every new PowerShell needs the PATH line from section 4.1 |
| Mock plan | Takes ~5–12 min; run it in the background **in-process** (`& .\scripts\mock-plan.ps1 -Environment dev,staging,prod`) – `powershell -File ... -Environment dev,staging,prod` passes one string and fails the ValidateSet. The script sets `$ErrorActionPreference = 'Continue'` around terraform (Windows PowerShell 5.1 otherwise stops on the first stderr line). The all-features run catches type errors that `validate` misses (e.g. a conditional returning a tuple or `[]`: use `try(map[key], [])`) |
| PowerShell bulk edits | Inside `@( ... )`, `'a' + "`n" + 'b'` is split by the comma operator and silently drops text. Use the editor's replace tool, or one double-quoted string with `` `n ``; check with `git --no-pager diff -U0` |
| Deleting folders | Recursive delete on the share: a single `-LiteralPath`, or `git rm -r` then `git reset` to keep it unstaged |
| Robocopy mirror | The auto-review asks for approval for `robocopy /MIR` to `C:\work\wbd` – approve it in the card (it is the scratch copy) |
| Checkov | Accepted findings get `#checkov:skip=<ID>:<reason>` inside the resource (same style as existing ones) |
| Shellcheck | Local files have CRLF: strip `\r` into a temp copy first, otherwise every line reports SC1017. CI checks the LF version in Git |
| Line endings | `.gitattributes` normalizes; CRLF/LF warnings on `git add` are expected |
| Executable bit | New `.sh` files: `git update-index --chmod=+x scripts/<file>.sh` |
| git push | Git cannot prompt for a password here. Push with the `gh` login: `git -c credential.helper= -c "credential.helper=!gh auth git-credential" push origin main` |
| Push approval | The agent's auto-review blocks pushes to `main`; the user approves the push in the approval card |
| App CI | Editing a workflow file triggers its CI; app CIs skip while `apps/<name>` is absent and `deploy.yml` then skips too |
| Requirement docs | xlsx/docx are generated, not hand-edited: edit `docs/requirements/tools/build_v3.py` and re-run it (`uv run --no-project --with openpyxl --with python-docx python build_v3.py <docs/requirements>`) |
| model_governance.py | Global option before the command: `python scripts\model_governance.py --thresholds data\model-thresholds.yaml check-thresholds` |
| Slides as images | Client decks are mostly images: `extract_pptx.py` saves them; read the images to see the diagrams |
| Python helpers | `uv run --no-project --with <pkg> python <script>` – no installs needed |

---

## 11. Next steps

### 11.0 Right now (after session 34)

1. v5 is pushed. Check `repo-checks` and `terraform` on GitHub (`gh run list --limit 5`) and fix
   anything red.
2. Session 35 verified `aws_resource_list_5.xlsx` and `devops_5_client_question.xlsx` against the
   code and aligned the five differences (see session 35). Lineage table properties now include
   `mmm_upstream_tables` and `mmm_delta_version` (`data/README.md`) – tell the data engineers.
3. Data / backend teams: `export-rds` writes Parquet + `_manifest.json` and lineage table
   properties, publisher `reference_data` handler + `MMM/Data` `ReferenceRowsPublished` metric
   (contract in `data/README.md`).
4. First real refresh: confirm the training-job trial component `<job>-aws-training-job` exists
   (lineage association); otherwise alarm `lineage-record-failed-<bu>` fires.
5. `gh` CLI: if the login expired, run `gh auth login --web --scopes repo,workflow`.
6. Send `devops_5_client_question.xlsx` to WBD; fill values as they arrive (section 11.2).

### 11.1 Process for the next requirement (requirement 6; same as used for 4 and 5)

1. **Read the new document** (`docs/requirements/tools/extract_pptx.py` for slides, read the images).
2. **Compare with what is built** (sections 1–5 of this file, `infra/modules/README.md`): replacement
   map removed / replaced / new / kept.
3. **Write the plan files** `docs/requirements/devops_plan_4.txt`, `PROJECT_CONTEXT_4.md` and generate
   `aws_resource_list_4.xlsx` + `wbd_mmm_ecs_final_4.docx` (copy `tools/build_v3.py` → `build_v4.py`).
   Mark open points `[ASK]`, assumptions `[ASM]`. **Stop for the user's verification.**
4. **Implement**: new/changed modules (each with a README) → dev stack (`infra/environments/dev`,
   `ecs/dev`) → `sync-environments.ps1` → workflows, scripts, docs, runbooks. Delete what is unused.
5. **Validate** (section 4.3), update the expected mock-plan counts.
6. **Update** the `_4` files with what was built (status, decisions, differences), the client
   question workbook, and this file.
7. **Push when asked**, then check the GitHub Actions runs and fix anything red.

### 11.2 Order of work once the client values arrive

1. Fill dev values (section 7) – `terraform.tfvars`, `infra/bootstrap/dev.tfvars`, `backend.tf`.
2. `aws configure sso` for dev (`docs/02`); `aws sts get-caller-identity`.
3. Bootstrap state; copy bucket and `state_kms_key_arn` into `backend.tf` / tfvars.
4. ACM certificate ISSUED in the workload region; Okta issuer + client ID from WBD.
5. First apply of dev from the laptop (sign-in off: the ALB answers 503). Confirm the SNS email subscriptions.
6. Give WBD DNS `dns_records_for_wbd` and WBD Okta `okta_app_settings`; client secret into
   `mmm/<env>/okta/alb-client`; `okta_sign_in_enabled = true`; apply.
7. `setup-github.ps1` for dev → Terraform runs from GitHub Actions from now on.
8. DB bootstrap (section 8).
9. When the app teams merge `apps/*`: CI builds `sha-<7>` → `deploy.yml` deploys to dev.
10. Run the "Validate" sections in `infra/environments/dev/README.md`.
11. Staging (tag `vX.Y.Z-rcN`), then prod (tag `vX.Y.Z` with change ticket).
12. Data platform values → `enable_data_platform = true` → fill `databricks/export-sp` (no extra
    DB user in v5), WBD sets up the UC external location and export jobs, `glue.yml` uploads
    the scripts → validate (`docs/10`); after the first approved model per BU (baseline published) →
    `enable_model_monitor_schedule = true`.
13. Release 1 gate (`docs/11`); Release 2 GenAI only after WBD approval (`docs/12`); handover (`docs/13`).

---

## 12. Session history

| # | When | User request | Result |
|---|---|---|---|
| 1 | Earlier sessions | Build v1 from `devops_plan_1.txt` (Steps 0–15) | v1 implemented and pushed (`52369fa`, `848dab8`, `211f89a`, …) |
| 2 | 4 Nov 2026 | Release 1 gate pack, GenAI, handover, reviews | Docs 11–13, runbooks; `PROJECT_CONTEXT.md` created |
| 3 | 5 Nov 2026 | Resume, reinstall tools after VDI reset | Tools reinstalled (section 4.1) |
| 4 | 5 Nov 2026 | "Are all things proper?" – review code vs docs, no code changes | Gap review; defects D1–D4 found |
| 5 | 5 Nov 2026 | Log in to GitHub CLI | `gh` logged in as `Yashwanth-wbd` |
| 6 | 5 Nov 2026 | New requirement `wbd_Presentation.pptx` – plan and architecture only | `devops_plan_2.txt`, `PROJECT_CONTEXT_2.md`, `aws_resource_list_2.xlsx`, `wbd_mmm_ecs_final_2.docx` |
| 7 | 5 Nov 2026 | Implement requirement 2; open points with simple industry defaults; remove/add services; DevOps only; update the files | v2 implemented (sections 1–5); D1–D4 fixed; docs/runbooks rewritten; `_2` files updated with implemented status + decisions |
| 8 | 5 Nov 2026 | "Is requirement 2 fully completed?" | DevOps code complete; 2 runbooks added; remaining = client values, AWS apply, app code, Q1–Q6 |
| 9 | 5 Nov 2026 | Push to GitHub | `89382f2` (v2), `bf4a051` (CI guards + shellcheck fix), `9504793` (context); all workflows green |
| 10 | 5 Nov 2026 | Confirm everything is pushed | Local = `origin/main`, nothing uncommitted |
| 11 | 5 Nov 2026 | Keep the chat context in one file | This file (`Project_memory.md`); doc generator scripts moved to `docs/requirements/tools/` |
| 12 | 5 Nov 2026 | Review the whole project against requirement 2 (no code), then "fix all" | Built the missing plan items: Step 9 alarms + 7 dashboards, backup of training-data/lakehouse, deploy dry run, actions pinned to SHAs; Cognito threat protection recorded as not applicable; doc fixes (docs/08, 09, 11, 13, runbooks README, module READMEs, xlsx cells); offline validation passed; pushed to `main` (`d52c7cf`), all workflows green |
| 13 | 5 Nov 2026 | Confirm code, docs and this file are pushed | Local = `origin/main`, nothing uncommitted; Dependabot PRs for the pinned actions may be open – review and merge |
| 14 | 5 Nov 2026 | Check the `_2` xlsx / plan / docx; second full review; slide-by-slide service check; DevOps-only confirmation; how to work with the app teams | `devops_plan_2.txt` status note (`1c92341`); sections 1.3 (3 SSM differences, evaluation, curves), 1.4 and 6.4 added; `PROJECT_CONTEXT_2.md` 4a updated; all pushed (`87f3b2f`) |
| 15 | 5 Nov 2026 | Chat lost on reinstall? Which approach (v1 or v2)? How to work without AWS admin on the VDI | Chat history is local to the machine – continue by attaching this file; recommended v2 (client deck, managed services); section 6.5 (access without admin) added and pushed (`29ee523`); Office lock files ignored (`35b8a47`) |
| 16 | 5 Nov 2026 | Full project re-read; refresh this file's header | "Last updated" and key commits in section 1 updated and pushed (`ed26c99`) |
| 17 | 5 Nov 2026 | What must the client provide before starting (only client-owned values), as an Excel | `docs/requirements/devops_2_client_question.xlsx` (44 inputs + 8 decisions) and its generator; section 7 and `docs/01` point to it; `docs/01` pinning row fixed; pushed |
| 18 | 6 Nov 2026 | Full walkthrough (no code); new requirement `wbd_Presentation_3.pptx` – plan and architecture only | `devops_plan_3.txt`, `PROJECT_CONTEXT_3.md`, `aws_resource_list_3.xlsx`, `wbd_mmm_ecs_final_3.docx`, `tools/build_v3.py` |
| 19 | 6 Nov 2026 | Implement requirement 3 (remove what is not needed, add new services, pipelines too) so the project is ready before the client values arrive | v3 implemented (sections 1.1, 1.2, 2, 5): Cognito + Aurora removed; Okta OIDC at the ALB, `rds`, `run-queue`, write-back, model monitor + drift alarms, governance baseline + `approval.json`; `deploy.yml`, `terraform.yml`, `model-governance.yml`, smoke / dry run / platform check; docs 00–13, runbooks (3 new), `data/README.md`; bugs found and fixed by the mock plan (dashboard conditional) and in `mock-plan.ps1` (stderr); all offline checks clean; `_3` files updated + `devops_3_client_question.xlsx` |
| 20 | 6 Nov 2026 | Push to Git; confirm this file is current and everything is pushed | `59333f0` pushed to `main`, workflows green; records updated to "pushed" and pushed; local = `origin/main` |
| 21 | 12 Nov 2026 | New architecture `Updated_1.pptx` – validate and give inputs only, no code | Review with comments; no code changes |
| 22–23 | 12 Nov 2026 | Delete `wbd_Presentation_4.pptx` and push; sign-in link for the repo; push the latest changes | `d9ea5c7` (deck added) and `252646f` (deck removed) on `main` |
| 24 | 12 Nov 2026 | Go through the whole project again (follow-up requirement coming) | Re-read; ready |
| 25 | 12 Nov 2026 | Architecture changed – create the `_4` files like the `_3` ones, no code | `WBD_MMM_Architecture_4.pptx`, `devops_plan_4.txt`, `PROJECT_CONTEXT_4.md`, `aws_resource_list_4.xlsx`, `wbd_mmm_ecs_final_4.docx`, `devops_4_client_question.xlsx`, `tools/build_v4.py` |
| 26 | 12 Nov 2026 | Review all `_4` docs for gaps | Gaps found (data lineage, slide-1 Lambda label, IAM Identity Center + SageMaker ENI in the docx, GenAI timing) – **deferred by the user** |
| 27–29 | 12 Nov 2026 | Implement v4 (no doc fixes yet); update `Project_memory.md`; say when ready to push | v4 implemented (sections 1.0, 1.0a, 2, 5): modules `glue` + `databricks-export`, ECS optimizer task + SSM pointer, `uploads` / `glue-assets` buckets, export + Glue + `PublishModelResults` in the state machines, monitoring, `glue.yml`, deploy / dry run / scripts, docs 01, 03, 05, 06, 07, 09, 10, 11, 13, runbooks (2 new, 1 removed), module + env READMEs, `data/README.md`; all offline checks clean (section 4.3). Pushed as `e2cac7b` |
| 30–33 | 13 Nov 2026 | v5 architecture `WBD_MMM_Architecture_5.pptx`: `_5` docs, complete v5 client questions, then implement the code | `_5` docs pushed (`e722304`, `828733a`); v5 implemented (section 1.0v5): Gold → RDS via the publisher (`rds-export/`, no `mmm_etl` / `rds/etl`), PublishReferenceData + SageMaker ML Lineage states, publisher sizing variables, optional CloudTrail data-events trail, dashboard rows; docs, runbooks, READMEs, `data/README.md`; offline checks clean |
| 34 | 13 Nov 2026 | Update `Project_memory.md` and push | This file updated (sections 1, 4.3, 5, 11, 12); v5 implementation pushed to `main` |
| 35 | 13 Nov 2026 | Verify the `_5` workbooks against the code and fix the differences | Staging / prod `cloudtrail_data_events_include_reads = true`; `data/README.md` lineage properties + `mmm_upstream_tables`, `mmm_delta_version`; `devops_plan_5.txt` publisher default 120 s / 512 MB; `build_v5.py`: alarm `lineage-record-failed-<bu>` (data platform alarms 9), training job `mmm-{e}-train-<refresh_id>`, lineage property names; `aws_resource_list_5.xlsx` + docx regenerated (client questions unchanged) |
| 36–38 | 14–17 Nov 2026 | v6 architecture `WBD_MMM_Architecture_6.pptx`: implement, explain for infra, build guide | v6 implemented (`4319645`), architecture-explained doc (`a7f1f12`), infra build guide + slide-by-slide doc (`1f85c79`) |
| 39 | 17 Nov 2026 | Review the v6 resource list; highlight changes | `aws_resource_list_6.xlsx` "Update (17 Nov 2026)" column + orange highlight, Release 2 labels (`44aff1a`) |
| 40 | 18–19 Nov 2026 | RFP read, is v6 the best fit, SageMaker/S3 counts, flow explained for a newcomer, who needs SageMaker | Answers in chat only. New standing rules: **no GitHub Actions** (CodePipeline + CodeBuild), **two accounts** (dev, prod; staging in dev), infra builds everything |
| 41 | 19 Nov 2026 | Dev resource list in waves; remove Glue; Databricks pending | Ordered dev list for infra; Glue / Athena removed after the move to Databricks |
| 42 | 19–20 Nov 2026 | New slide 1 (Databricks Lakeflow + Delta Lake instead of Glue); SageMaker Studio features; repo structure; Databricks questions | See section 13 |
| 43 | 20 Nov 2026 | AWS CLI login from the VDI | `aws login` returned 400 and CloudShell was blocked; access requested from infra |
| 44 | 23 Nov 2026 | v7 (`WBD_MMM_Architecture_7.pptx`): final full resource list; SageMaker checks; CLI login works | Section 13.3 list; `aws login --profile mmm-dev` works; first read-only audit (section 13.4) |
| 45 | 24 Nov 2026 | Re-audit; Studio space errors (DefaultSpaceSettings, StartSession) | Audit unchanged vs 23 Nov; infra fixed DefaultSpaceSettings; StartSession requested |
| 46 | 25 Nov 2026 | Store this chat in `Project_memory.md` and push | Section 13 added; pushed |
| 47 | 26 Nov 2026 | Python on PATH; AWS CLI via gimme-aws-creds; Unified Studio check; v8 slide 1 review; read-only audit; updated list for infra | Python 3.12 moved ahead of the Store alias in user PATH; Unified Studio **not enabled** (no DataZone domains); section 14 |
| 48 | 27 Nov 2026 | Does v8 fit the project / gaps; confirm the list is slide 1 only; save to memory | Section 14.5 gaps; list confirmed ready to share (slide 1 only, Databricks excluded) |
| 49 | 27 Nov 2026 | Slide 2 advice; explain slide 1 resources; build and validate the full Dev service list document | `docs/requirements/updated_service list.docx` (from `Questionnaire MMM AWS Infra.docx`); new read-only findings and blockers in 14.7 |
| 50 | 30 Nov 2026 | Final check of the service list document against both v8 slides | Coverage confirmed (Databricks / Iceberg excluded); AWS unchanged since 27 Nov; added data lineage (on hold) and Okta MFA lines; **document confirmed ready to share** |

---

## 13. Infra phase on v7 (19–25 Nov 2026) – current state

### 13.1 Standing rules (in addition to section 3)

* **We don't create AWS resources.** WBD infra builds everything with its own IaC. Our job: architecture, flow,
  resource list, verify what infra built, CI/CD design (buildspecs, Dockerfiles), onboarding the teams.
* **AWS CLI = read-only only** (list / describe / get). Never create, change or delete anything.
  Login: `aws login --profile mmm-dev --region us-east-1` (uses the Okta console session from AppCenter →
  AWS WBD IO; click the session in the browser). The session expires daily – log in again. CLI path:
  `C:\Users\yn\tools\awscli\Amazon\AWSCLIV2` (open a new terminal if `aws` is not found). CloudShell is
  blocked for the developer role (not needed now).
* **CI/CD: AWS CodePipeline + CodeBuild only** (no GitHub Actions for delivery). **Two accounts:** dev and
  prod; staging runs in the dev account.
* Accepted substitutions (don't flag): ECS not EKS, Step Functions not MWAA, SageMaker registry, no WAF.
* No code or docs unless asked; push only when asked.

### 13.2 Architecture v7 in short

* **Slide 1 (models, Release 1):** EventBridge → Step Functions → **Databricks Lakeflow jobs** (ingestion →
  Bronze → Silver → Gold, Delta Lake on S3, data quality in the jobs) → feature export → **training Parquet
  in S3 (immutable, Object Lock)** → **SageMaker** training → evaluation (baseline → channel lift → title
  adjustment) → registration in the **Model Registry (one group per BU)** → human approval → approved
  models and **response curves in S3** → predictions written back to Gold and to RDS. **Glue and Athena are
  removed.** Slide 1 is still marked DRAFT; the Databricks details are pending a call with the WBD
  Databricks team.
* **Slide 2 (application):** Okta → internal ALB → ECS UI + API (FastAPI, LangGraph explanation tool) →
  uploads to S3 → SQS → dispatcher Lambda → Step Functions → ECS inference & optimization task (model
  summarizer, optimizer, simulation) using the approved curves → results publisher Lambda → RDS PostgreSQL
  (plans, runs, allocations) + S3 run evidence → UI. 50–150 planners at once. **Bedrock = Release 2.**
* **MLflow** = experiment tracking only (not deployment). There are no SageMaker endpoints; the optimizer
  runs on ECS.
* **Teams:** data engineers → Databricks (`aicoe-mmm-dataintegration-dbx`); data scientists → SageMaker
  (modelling repo); frontend (`aicoe-mmm-platform-frontend`); backend (`aicoe-mmm-platform-backend`);
  DevOps → buildspecs, Dockerfiles, pipelines, verification. The handoff between data engineers and data
  scientists is the training-data bucket (agree the Parquet schema and its version).
* **Repos:** recommended a 4th repo `aicoe-mmm-platform-modelling` (training/, optimizer/, common/,
  configs/, tests/, buildspec-train.yml, buildspec-optimizer.yml; CPU images, no CUDA; optimizer = ECS
  task, not a SageMaker endpoint). Fallback: a `modelling/` folder in the backend repo with CODEOWNERS
  and path-filtered pipelines.
* **Instances:** CPU only. Notebooks ml.t3.medium by default, ml.m5.xlarge / 2xlarge for modelling,
  ml.r5 if memory runs out; training ml.m5.2xlarge, processing ml.m5.xlarge. "Serverless" isn't
  available for Studio notebooks or jobs here (MLflow App is serverless).

### 13.3 Resource list sent to infra (dev)

* **Wave 1 (now):** KMS; IAM / Identity Center (DataEngineer, DataScientist, DevOps and developer access;
  roles for SageMaker, Studio, Step Functions, Scheduler); S3 training-data (Object Lock), models, logs;
  SSM `/mmm/dev/images/sagemaker-training`; SageMaker (Studio VPC-only, user profiles, MLflow App,
  3 registry groups `mmm-dev-usnetworks` / `-streaming` / `-theatrical`, execution role, idle shutdown
  60 min); ECR `mmm/sagemaker-training`, `mmm/optimizer`; Step Functions refresh + drift; EventBridge +
  Scheduler (schedules off at first, on-demand rule, model-approved rule); SNS alerts; CloudWatch logs,
  alarms and training dashboard; CodePipeline + CodeBuild for the modelling repo (GitHub
  `wcet-enterprise-tech`); security groups; VPC endpoints; quotas.
* **Wave 2 (after the Databricks call):** lakehouse / landing buckets, Unity Catalog role, Databricks
  service principal secret + host / job ID parameters, Databricks job trigger Lambda, Databricks steps
  in model refresh, Databricks / data quality alarms, network to Databricks.
* **Wave 3 (application):** RDS + Proxy, ECS cluster + services + tasks, internal ALB + ACM + DNS + Okta app,
  SQS + DLQ, dispatcher and publisher Lambdas, optimization workflow, uploads / results buckets, ECR ui /
  api, app pipelines, alarms, dashboards, Backup, security groups, Fargate / Lambda quotas.
* Then networking, the account baseline (CloudTrail, GuardDuty, Security Hub, Config, flow logs, Budgets)
  and Release 2 (Bedrock).

### 13.4 What infra has built (read-only audit, 24 Nov 2026)

Account `aws-aicoe-mmmplatform-dev` (us-east-1), VPC `vpc-00bec150f210445c5`, resource prefix
`mmmplatform-use1-vpc1-`.

| Item | Status |
|---|---|
| SageMaker domain `d-nsrrlr98oqfb` | InService, VPC only, SSO sign-in, 11 user profiles, default space settings fixed by infra on 24 Nov |
| MLflow App `mmmplatform-use1-vpc1-dev-mmm-platform` | Created (MLflow 3.16), artifacts bucket `…-dev-mlflow-artifacts` |
| Model Registry | 3 groups, Completed, 0 versions (expected) |
| SageMaker roles | `…-dev-sagemaker-developer-role` (default execution role), `…-dev-sagemaker-shared-role`; both have AmazonSageMakerFullAccess + a Bedrock policy (ask to narrow) |
| S3 | training-data, models, logs, mlflow-artifacts (+ landing, lakehouse, uploads, results, approved-worm, exports, glue-assets); KMS + versioning on data buckets; **no Object Lock on training-data** |
| KMS | One data key `…-dev-key-alias` for the buckets (no per-BU keys); domain uses default encryption |
| Instance types | t3.medium, m5.large / xlarge / 2xlarge visible; GPUs hidden; r5.xlarge / r5.2xlarge / m5.4xlarge hidden |
| Quotas | Training ml.m5.2xlarge 30; processing ml.m5.xlarge 16 |
| Network | S3 gateway endpoint only; NAT gateways give AWS + internet access (pip works); SGs `…-dev-sagemaker-rules`, `…-nonprod-vpc-endpoints` |
| CodePipeline | `github_connection` exists but **PENDING** (GitHub org admin must approve) |
| Missing | SSM parameter, ECR repos, Step Functions, Scheduler / MMM rules, SNS topic, MMM alarms / dashboards, CodePipeline / CodeBuild projects, Step Functions / Scheduler roles |

### 13.5 Open items (chase with infra / WBD)

1. Enable Object Lock on `…-dev-training-data` (GOVERNANCE in dev).
2. Idle shutdown 60 min for JupyterLab / Code Editor.
3. `sagemaker:StartSession` on `space/d-nsrrlr98oqfb/*` for the SageMaker roles (remote access from
   Cursor / VS Code), plus confirmation that remote IDE access is allowed.
4. Create the missing Wave 1 items (section 13.4 "Missing").
5. GitHub org admin approves the AWS Connector app (`github_connection`).
6. Narrow the SageMaker role permissions; KMS per-BU decision; remove `glue-assets`; VPC endpoints
   vs NAT; confirm the Okta groups assigned to the domain.
7. Create the modelling repo `aicoe-mmm-platform-modelling` (or use the backend `modelling/` fallback).
8. Databricks call: workspace / account, Unity Catalog storage credential + external locations, source
   tables, service principal for Step Functions, network to the workspace API, deployment (Asset
   Bundles), contact and timeline.
9. Clarify: who writes the training Parquet (Databricks job); whether the R1 LangGraph explanation needs an
   AI model (Bedrock is Release 2); sign-off on slide 1 (DRAFT).

### 13.6 Next steps (DevOps)

1. Re-run the read-only audit when infra reports progress (same commands as 24 Nov).
2. Test Studio end to end with a data scientist: space → `pip install` → S3 → MLflow run → small training
   job → registered version.
3. Studio → GitHub for users (personal token or SSH, org SSO authorization) – write a short how-to.
4. Training image Dockerfile + `buildspec-train.yml` with the data scientists once ECR and CodeBuild exist.
5. Update `aws_resource_list` (xlsx) to v7 if asked (CodePipeline, two accounts, Glue / Athena removed,
   Databricks Lakeflow).

---

## 14. Architecture v8 (26–27 Nov 2026) – current state

### 14.1 Access and tools

* **AWS CLI:** `aws login` is replaced by **gimme-aws-creds** (run by the user in their terminal). Profile
  `844560740667`, role `aws-aicoe-mmmplatform-dev-developer`. The session lasts about **1 hour**; on
  `ExpiredToken` ask the user to run gimme again. Still **read-only only**.
* **Python:** `C:\Users\yn\tools\python` (3.12.10, pip 26.3) moved to the front of the user PATH (ahead of
  the WindowsApps Store alias). Terminals opened before the change need a Cursor restart or a PATH refresh.
* **SageMaker Unified Studio:** not enabled (`aws datazone list-domains` is empty). We use standard
  SageMaker Studio, domain `d-nsrrlr98oqfb`.

### 14.2 What v8 changed (slide 1 only; slide 2 unchanged)

* Databricks: consume approved gold tables from the source catalog → Bronze → Silver → Gold (per-BU
  modelling tables) in a new catalog. **Gold is written as Iceberg (UniForm)**, stored in S3 and exposed
  through the **Iceberg REST catalog** (Unity Catalog).
* **SageMaker reads Gold directly (no copy):** multi-stage training (adstock, saturation) → evaluation
  (baseline → channel lift → title adjustment) → registration. SageMaker in the VPC (VPC ENI).
* Outputs: **results publisher Lambda → RDS PostgreSQL** (plans, runs, allocations, predictions, lift and
  evaluation results); **SageMaker Registry + S3** (approved models, response curves, drift monitoring).
* Control plane / bottom strip: lineage and observability, code repo, RBAC SSO/MFA, Bedrock, guardrails;
  IAM, IAM Identity Center, KMS, Secrets Manager, SGs, VPC routes; CloudWatch, CloudTrail, Terraform, CI/CD.
* **Removed vs v7:** training Parquet export and the training-data handoff (Object Lock), refresh Step
  Functions and EventBridge on slide 1, predictions written back to Gold. Step Functions remains only on
  slide 2 (app async runs). EventBridge appears on neither slide.
* **Iceberg** = open table format (files + metadata in S3) readable by many engines. Owned by the
  Databricks side; AWS infra only provides the bucket, IAM / KMS access, the catalog secret and the network
  path. Slide 1 is a low-resolution Zoom screenshot – ask for the original.

### 14.3 Read-only audit (26 Nov 2026)

| Item | Status |
|---|---|
| KMS | `…-dev-key-alias` (data), encipher, tfstate; SageMaker role can decrypt; **domain KmsKeyId null** |
| S3 | approved-worm, **artifacts (new, 25 Nov)**, exports, glue-assets, lakehouse (empty), landing, mlflow-artifacts, models, results, training-data, uploads (all KMS data key + versioning); logs bucket **no KMS key, versioning off**; **no Object Lock anywhere** |
| SageMaker role S3 access (IAM simulation) | mlflow-artifacts allowed; **models, training-data, lakehouse denied**; `secretsmanager:GetSecretValue` denied; **`sagemaker:StartSession` now allowed** |
| SageMaker domain | InService, VPC only, 11 profiles, 4 spaces; **idle shutdown not set; DefaultSpaceSettings null** |
| MLflow / Registry | MLflow App Created (3.16); 3 groups, 0 versions |
| ECR | renamed `dev/mmmplatform-sagemaker-training`, `dev/mmmplatform-optimizer`, `-backend`, `-frontend` (scan on push, AES256) |
| CI/CD | backend + frontend CodePipeline and CodeBuild exist; **`github_connection` AVAILABLE**; no modelling pipeline |
| Secrets Manager | `/mmmplatform-use1-vpc1/dev/mmmplatform-db-creds`, app / monitor secrets, Slack webhooks, bastion keys |
| Missing | SSM parameter, Step Functions, Scheduler, MMM EventBridge rules, MMM SNS topic, MMM Lambda, RDS, MMM alarms, dashboards |
| Network | S3 gateway endpoint only; 2 NAT gateways; SageMaker SG egress open |
| CloudTrail | WBD central org trails (read + write) |
| Quotas | training ml.m5.2xlarge 30, processing ml.m5.xlarge 16 |

### 14.4 Updated slide 1 list for infra (Databricks excluded; confirmed ready to share 27 Nov)

* **Done:** KMS data key; S3 models, logs, mlflow-artifacts, artifacts; SageMaker domain, profiles,
  MLflow, 3 registry groups, CPU-only types; ECR training + optimizer; backend / frontend pipelines and
  GitHub connection (slide 2, listed because they exist); quotas; CloudTrail; Secrets Manager.
* **Pending (create / change):**
  1. IAM: SageMaker developer + shared roles read/write on `…-dev-models`.
  2. SageMaker: idle shutdown 60 min; DefaultSpaceSettings with the execution role.
  3. KMS: set the domain KMS key to `alias/mmmplatform-use1-vpc1-dev-key-alias`.
  4. SSM `/mmm/dev/images/sagemaker-training`.
  5. CodePipeline + CodeBuild (+ role) for the modelling repo → training and optimizer images to ECR.
  6. Results publisher Lambda + role + SG (RDS 5432), in the VPC (shared with slide 2; RDS in the slide 2 list).
  7. CloudWatch: Lambda log group; alarms for training job failed, results publish failed, model drift
     (metric to be confirmed); one MMM dashboard.
  8. SNS: one MMM alerts topic (alarm target) + email contacts (user to fill).
  9. S3: remove glue-assets; confirm logs bucket KMS / versioning; confirm approved-worm Object Lock.
* **Removed from the Wave 1 list:** refresh / drift Step Functions, EventBridge + Scheduler, refresh-failed /
  overdue alarms, per-BU KMS keys, Step Functions / Scheduler roles (can return if AWS-side
  orchestration is chosen).
* **Optional:** interface VPC endpoints (NAT works).
* **On hold (Databricks):** SageMaker access to lakehouse / Gold Iceberg; Databricks catalog credential
  secret; network to Databricks; training-data bucket + Object Lock; retraining trigger; DataEngineer AWS
  access.
* Add a header line when sharing: "Based on Architecture v8, slide 1. Databricks items and slide 2 services
  follow separately."

### 14.5 Gaps in v8 (raise with the architect)

1. No retraining trigger shown although "auto / triggered refresh" is promised (Databricks job, SageMaker
   Pipelines or Step Functions?).
2. Reproducibility: Gold keeps changing – each training run must log the **Iceberg snapshot ID** (e.g. in
   MLflow) to replace v7's immutable Parquet.
3. Drift monitoring: where it runs, how often, who is alerted.
4. Model approval and promotion: who approves, how the optimizer picks up the approved model / curves,
   dev → prod across the two accounts.
5. SageMaker → Databricks: catalog credentials, NAT vs PrivateLink, lakehouse KMS / bucket access,
   same or different AWS account (Databricks ADD).
6. Predictions no longer written back to Gold – confirm nobody in Databricks / BI needs them.
7. Smaller: MLflow not drawn; publisher Lambda trigger not shown; RDS shown in "Outside VPC" box;
   lineage owner unclear; slide 1 is a low-resolution screenshot.

### 14.6 Next steps

1. User shares the 14.4 list with infra (fill SNS contacts).
2. Slide 2 list next (RDS, ECS, SQS, dispatcher Lambda, app Step Functions, ALB, Okta / Identity Center,
   Bedrock = R2) – same method: read-only audit → create / change / remove.
3. Databricks list once the ADD arrives (expected after Thanksgiving).
4. Re-audit after infra changes (gimme login first).

### 14.7 Full Dev service list document (27 Nov 2026) – supersedes 14.4

* **File:** `docs/requirements/updated_service list.docx`, built from the user's `Questionnaire MMM AWS Infra.docx`
  (Downloads). Sections 1–12 answered with the real Dev values; **section 13** = service list, Dev only, both slides,
  Databricks / Iceberg excluded. Each line tagged Existing / Change / Create / Remove / Confirm / Optional.
  Built with python-docx (installed with `pip install --user python-docx`) from a temp script; the user fills
  `<wbd-domain>` and the SNS contacts before sending.
* **Section 13 outline:** 13.0 blockers; 13.1 foundation (1 KMS, 2 IAM / Identity Center, 3 VPC, 4 security groups,
  5 S3, 6 Secrets Manager, 7 Parameter Store); 13.2 modelling (8 SageMaker, 9 ECR, 10 results publisher Lambda);
  13.3 application (11 ECS, 12 ALB / ACM / DNS, 13 Okta, 14 RDS (+ Proxy, developer DB access), 15 SQS, 16 run
  dispatcher Lambda + optimization Step Functions); 13.4 operations (17 SNS, 18 CloudWatch / X-Ray, 19 CodePipeline /
  CodeBuild, 20 WBD central security, 21 Budgets / tags, 22 quotas, 23 Backup (optional), 24 Bedrock (only if the
  LangGraph explanation tool is Release 1)); 13.5 on hold / removed / Release 2.
* **New read-only findings (27 Nov):**
  * **`sagemaker:CreateTrainingJob` explicitly denied** for both SageMaker roles (deny from outside the account,
    likely an org SCP; no matched statement). Processing jobs, pipelines, model packages allowed; endpoints denied
    (fine – no endpoints).
  * `bedrock:InvokeModel` explicitly denied (SCP) although the backend task role and developer role have Bedrock.
  * CodeBuild backend / frontend: **privileged mode off** (Docker builds fail). Pipelines track branch **dev**;
    both failed 25 Nov – **no `buildspec.yml` in the repos** (DevOps / app teams to add, plus `imagedefinitions.json`).
  * ECR repos all empty → ECS services 0 / 2 running (`CannotPullContainerError`). ECS Exec enabled on backend;
    circuit breaker off; Container Insights off; autoscaling 2–4.
  * ALBs: HTTP 80 only, target groups `/health` and `/api/health`, SGs allow 80 / 443 from 10.0.0.0/8; no ACM
    certificate; no Route 53 zones.
  * Network: VPC `10.52.0.0/16` + `10.61.252.0/24`; app-private /20, db-private /27, public /27 in 1a / 1b; WBD
    connectivity through **virtual private gateway `vgw-0e3a7b105e4d6d3c1`** (not Transit Gateway); flow logs on.
  * Backend task role: broad template (secrets, SSM, SQS, Bedrock, `sagemaker:*`, DynamoDB, Textract, SES …) but
    **no S3 and no Step Functions** – change to least privilege.
  * Developer role `aws-aicoe-mmmplatform-dev-developer` = ReadOnlyAccess + Bedrock / Textract / Comprehend; cannot
    start pipelines, ECS Exec, read secrets, send to SQS.
  * KMS data key policy names only CloudWatch Logs, log delivery and Auto Scaling – add CloudWatch / Budgets (SNS),
    SQS, RDS and the new roles.
  * No RDS, SQS, MMM Lambda, Step Functions, Backup plan, Budgets; GuardDuty detector exists; Fargate vCPU 4000,
    Lambda concurrency 1000; log retention 90 days.
* **Decisions in the document:** logs bucket stays SSE-S3 (ALB access logs don't support SSE-KMS) + versioning;
  dev-training-data used now for interim sample datasets (Databricks handoff / Object Lock on hold); RDS Proxy
  recommended; developer DB access via SSM bastion or VPN range (infra chooses); confirm one vs two ECS clusters /
  ALBs, Okta at the ALB vs in the app, file upload via API vs presigned URL, certificate source.
* **30 Nov 2026 – final check:** every box on v8 slides 1 and 2 mapped to an item in section 13; re-audit showed
  no change in AWS since 27 Nov (training still denied, privileged mode off, no RDS / SQS / Lambda / Step Functions /
  ACM / SSM / SNS, ECR empty, domain KMS / idle shutdown / DefaultSpaceSettings still null, models bucket still
  denied). Added: data lineage → Databricks Unity Catalog (on hold); MFA via the WBD Okta sign-on policy. The
  document is **final and ready to share** (user fills `<wbd-domain>` and SNS contacts; infra starts with 13.0).
* **Rebuilding the document:** see 14.8 for the build scripts (now in `docs/requirements/tools/`). If Word has the file open, save as `updated_service list (new).docx` and swap after the user closes it.

### 14.8 Split into two documents for infra (30 Nov 2026) – supersedes 14.7

* **Scope rules (user):** Dev only; completely exclude Databricks, Iceberg, Release 2 (Bedrock, guardrails, GenAI,
  LangGraph, AgentCore), staging and prod. No wording asking WBD / infra to confirm or decide – every decision and
  approval comes from the MMM project team (owners); infra only creates / applies. Both documents carry an
  **Approval** line saying so.
* **`docs/requirements/updated_service list.docx` – new resources only** (questionnaire sections 1–12 answered,
  section 13 = 16 items, none exist in AWS today):
  13.1 foundation – 1 IAM roles (dispatcher, publisher, Step Functions, optimizer, migrate, RDS Proxy, modelling
  CodeBuild, lambdas CodeBuild, bastion), 2 DB subnet group, 3 security groups (rds, rds-proxy, two Lambdas,
  optimizer, bastion), 4 Okta client secret `/mmmplatform-use1-vpc1/dev/okta-client`, 5 SSM parameters
  (`/mmm/dev/images/sagemaker-training`, `/mmm/dev/okta/issuer`, `/mmm/dev/optimization/max_concurrent_runs` = 10,
  `/mmm/dev/ecs/optimizer_task_definition`); 13.2 modelling – 6 results publisher Lambda; 13.3 application –
  7 optimizer + migrate task definitions (existing backend exec role), 8 ACM + HTTPS 443 + DNS for
  `mmm-dev` / `mmm-api-dev.<wbd-domain>`, 9 Okta app, 10 RDS PostgreSQL 16 + RDS Proxy + SSM bastion (t4g.nano),
  11 SQS + DLQ, 12 run dispatcher + Step Functions `…-dev-optimization`; 13.4 operations – 13 SNS
  `…-dev-mmm-alerts` (topic policy for cloudwatch / events / budgets), 14 CloudWatch logs / alarms / dashboard +
  EventBridge rule `…-dev-sagemaker-job-failed` (no native training-failed metric), 15 modelling pipeline + CodeBuild
  `…-dev-codebuild-mmmplatform-lambdas`, 16 Budgets.
* **`docs/requirements/existing_resources_changes.docx` – 15 changes to existing resources:**
  Priority 1 – SageMaker roles (CreateTrainingJob exception, S3 on dev-models / dev-training-data, PassRole,
  ssm:GetParameter `/mmm/dev/*`, invoke results publisher), domain idle shutdown 60 min + DefaultSpaceSettings,
  CodeBuild privileged mode, backend task role (add S3 / states / rds-db, remove unused AI / DynamoDB / SES / sns:* /
  cloudwatch:*), task exec roles (secrets + kms:Decrypt). Priority 2 – backend pipeline stage for the lambdas
  CodeBuild, **backend-tier SG `sg-0fc50122ca729f500` outbound 5432 to rds-proxy** (egress today only 80 / 443),
  ECS circuit breaker, ALB 80 → 443 redirect, KMS key policy (cloudwatch / events / budgets + new roles), db-creds
  rotation 30 days, developer role permissions. Priority 3 – S3 (logs versioning, uploads lifecycle 90 / 30 days,
  delete glue-assets), trim frontend task role, replace AmazonSageMakerFullAccess.
* **Dropped because already in AWS:** Container Insights, ALB access logs, ECR lifecycle, CodeBuild ECR push
  (`codebuild-dev` has ECR full access), pipeline role ecs / PassRole / StartBuild; domain KMS (only settable at
  creation).
* **Already present and relied on:** ECR repos backend / frontend / optimizer / sagemaker-training; buckets models,
  results, uploads, training-data, artifacts, logs; model package groups `mmm-dev-theatrical` / `-usnetworks` /
  `-streaming`; two NAT gateways + S3 gateway endpoint (Lambda / task egress); WBD org CloudTrail trails; two ECS
  clusters (slide says one – kept two, optimizer runs in the backend cluster).
* **Final check 30 Nov:** every v8 slide 1 (image only in the pptx) and slide 2 box in scope maps to an item; scans
  show 0 hits for databricks / iceberg / bedrock / agentcore / release 2 / confirm / staging. Ready to send – user
  fills `<wbd-domain>` and `<contacts>`.
* **Project GitHub repos (org `wcet-enterprise-tech`, team `aicoe-mmm-developers`, Write) → AWS (checked 30 Nov):**
  `aicoe-mmm-platform-frontend` → existing frontend pipeline (branch dev) → ECR `dev/mmmplatform-frontend` → frontend
  ECS; `aicoe-mmm-platform-backend` → existing backend pipeline (branch dev) → ECR `dev/mmmplatform-backend` → backend
  ECS, plus the two Lambdas and the DB migrations via the new lambdas CodeBuild stage (change 6);
  `aicoe-mmm-platform-modelling` → new modelling pipeline (item 15) → ECR `dev/mmmplatform-sagemaker-training` and
  `dev/mmmplatform-optimizer` (training code + optimizer / simulation / summarizer); `aicoe-mmm-dataintegration-dbx`
  → out of scope (Databricks). CodeStar connection `github_connection` is AVAILABLE and is reused. This repo
  (`Yashwanth-wbd/wbd-aws-devops`) is our docs / notes repo only – infra provisions with its own IaC.
* **Open points with the teams:** (1) agree that the Lambda + migration code lives in the backend repo and the
  optimizer code in the modelling repo (only pipeline wiring changes if not); (2) the WBD GitHub org admin checks
  that the GitHub app behind `github_connection` has access to `aicoe-mmm-platform-modelling`, otherwise the
  modelling pipeline fails at Source.
* **Explaining to infra:** a plain-language walkthrough of the slide 1 / slide 2 flows, each section 13 item and each
  change (with likely infra questions: why RDS, why RDS Proxy, optimizer as a task, two clusters, no new endpoints /
  NAT, CloudTrail via org trails, order of work: changes Priority 1 → section 13 → Priority 2 → Priority 3) was given
  in chat on 30 Nov – no document added.
* **Domain from WBD (30 Nov) – applied to `updated_service list.docx`:** end-user URL
  `https://dev.mediaallocationplatform.wbd.com` (frontend ALB); API `api.dev.mediaallocationplatform.wbd.com` (backend
  ALB – user chose a second hostname, an ALB target group can't be shared across ALBs). Okta: login redirect
  `/login/callback`, logout redirect `/signed-out`, scopes openid / email / profile + one custom role scope (name not
  given yet), no AppCentral logo for Dev. Doc changes: ACM cert (DNS validation) for both names, WBD DNS CNAMEs,
  Okta secret = client ID + secret, new SSM params `/mmm/dev/app/base_url` and `/mmm/dev/api/base_url`.
  **The user edited this .docx in Word** (repo URLs etc.) – edit it directly from now on; `build_create_only.py` is
  out of date and must not be re-run.
* **Re-audit 1 Dec (after infra's SageMaker updates) – `existing_resources_changes.docx` rebuilt:**
  * Shared SageMaker role: done (S3 models / training-data, PassRole, ssm /mmm/dev/*, invoke publisher, training
    allow – inline `…-sagemaker-shared-space-policy`).
  * SageMaker **developer** role: nothing added – infra put the same statements on the **user** role
    `aws-aicoe-mmmplatform-dev-developer` (inline `mmmplatform-developer-policy`) by mistake. Developer SageMaker role
    already has KMS, ECR pull, ENI, CreateModelPackage, PutMetricData, logs.
  * `CreateTrainingJob` still **explicitDeny from SCP** (AllowedByOrganizations = False) for both roles – needs the
    WBD org / cloud team exception; the role-level allow has no effect.
  * Domain `d-nsrrlr98oqfb` untouched (last modified 23 Nov): no idle shutdown, DefaultSpaceSettings null
    (DefaultUserSettings already has the developer role + sg-0f316f6a2c56bc306).
  * User developer role now also has S3 on all Dev buckets, states Start / Describe, RetryStageExecution,
    codebuild StartBuild → item 12 reduced to StartPipelineExecution, ECS Exec / UpdateService, states:StopExecution,
    SQS SendMessage / PurgeQueue, ssm:StartSession (bastion).
  * Items 3–11 and 13–15 unchanged in AWS. No new section 13 resources created yet.
  * Both documents confirmed final and shared with infra; send them together (Priority 2 changes depend on new
    resources).
* **Build scripts:** `docs/requirements/tools/build_create_only.py` and `build_changes.py` (python-docx; the create
  script reads the questionnaire from Downloads). Edit them with the StrReplace tool – PowerShell `.Replace` on text
  with "–" / "→" silently did nothing and earlier fixes were lost on rebuild.

### 14.9 Architecture v9 – final (3 Dec 2026) – supersedes the architecture parts of 14.2–14.8

* **File:** `docs/requirements/WBD_MMM_Architecture_9.pptx` (final, replaces v8). Read with zipfile + regex
  (python-pptx is not installed).
* **Slide 1 (modelling):** Databricks → Iceberg (both out of scope) → SageMaker training / evaluation / registration →
  Model Registry + S3 (models, curves, metadata, drift). **The results publisher and RDS are no longer on slide 1** –
  models live only in S3 + the Registry; SageMaker does not call the publisher.
* **Slide 2 (application):** Okta → internal ALB HTTPS → ECS UI + API → S3 uploads → SQS → dispatcher Lambda → Step
  Functions → ECS optimizer task (summarizer, optimizer, simulation) → S3 results → **results publisher Lambda → RDS**
  (one RDS, slide 2 only). New Iceberg → UI "data quality metrics" link – excluded (Iceberg).
* **Read-only audit 3 Dec:** no section 13 resource exists yet (no new roles, SGs, SSM params, Lambdas, task
  definitions, ACM / HTTPS listeners, RDS, SQS, Step Functions, SNS, alarms, pipelines, budgets); Okta app done by
  WBD; all four ECR repos empty. Changes doc: items 1 and 2 done (2 Dec) except the SCP; items 3–15 still pending.
  Infra had not built the publisher / RDS / Step Functions, so the v9 corrections don't clash with their work.
* **`updated_service list.docx` (edited directly with python-docx, changes in blue `0070C0`; backup
  `%TEMP%\updated_service_list_before_v9.docx`):** diagram row → v9; blue note under "13. New AWS Resources to
  Create"; headings now 13.1 Foundation, **13.2 Application (slide 2)** (holds item 6 publisher onward), 13.3
  Operations and CI/CD – item numbers 1–16 unchanged; publisher role reads only `dev-results` + RDS Proxy / secret /
  VPC / logs; item 6 = writes optimization results to RDS, invoked only by Step Functions (item 12); item 10 RDS =
  plans, runs, allocations. Not changed (offered, not approved): item 4 still says Okta client ID + secret and item
  9 "web application" – WBD set up an **SPA + PKCE** app (client ID `0oa2vwu3wr1JRtFcS0h8`, no secret).
* **`existing_resources_changes.docx` (rebuilt from `build_changes.py`, which now has `BLUE` and `new=True` on
  `item()` / `sub()`; backup `%TEMP%\existing_resources_changes_before_v9.docx`):** header → v9 + blue note; item 1
  done for both SageMaker roles, open only the SCP `CreateTrainingJob` exception (raised with GICT-AI-CG); item 2
  done (idle shutdown 60 min + DefaultSpaceSettings); **new item 16 (Priority 3)** – remove `lambda:InvokeFunction`
  on the publisher from the SageMaker roles (not needed in v9; do with item 15). 16 items total.
* **Scans 3 Dec:** both documents 0 hits for databricks / iceberg / bedrock / release 2 / staging / v8; the one
  "confirm" match in the service list is inside the user's contacts list.
* **Open (not in the documents):** single ECS cluster – recommended keeping the backend cluster and moving the
  frontend service into it (both clusters have 1 service, 0 tasks); user not decided yet. Okta still needed from
  WBD: issuer, audience, scope name, groups claim, trusted origin.

### 14.10 Architecture v12 – final (4 Dec 2026) – supersedes 14.9

* **Path to v12:** `new_ppt.pptx` (our review of v9: v9 + 10 green additions + summary slide) → v10 / v11 by the
  architect → I edited v11 slide 2 on request → **`WBD_MMM_Architecture_12.pptx` = final** (2 slides). All four pptx
  files are in `docs/requirements/`. Slides read with PowerPoint COM (`Slide.Export` to PNG) + zipfile text dump.
* **v12 flow:**
  * Slide 1: Gold refresh event → **EventBridge** → SageMaker pipeline (train → evaluate → register Pending) →
    model owner approves → Registry + S3. Manual refresh: UI → API → SageMaker pipeline.
  * Slide 2: Okta (SPA + PKCE) → internal ALB → ECS UI (dashboard + model refresh) / API → S3 uploads → SQS →
    dispatcher Lambda → Step Functions → ECS optimizer (reads curves + upload from S3) → S3 outputs → Step Functions
    invokes the **results publisher** (success and failure) → RDS → API → UI. Same EventBridge event → **ECS
    data-quality publisher** → RDS → API → UI dashboard. Green boxes [5]–[10]: DLQ / retries, alerts, CI/CD, RDS
    Proxy, identity, data-quality ingestion.
  * Explained to the user: files go once to S3; SQS / Lambda / Step Functions carry only small "start run X"
    messages; S3 = files, Registry = which model is approved, RDS = what the UI shows; rollback per component
    (ECS circuit breaker, task definition revisions, Lambda aliases, Registry reject, RDS snapshot).
* **Known v12 slide gaps (text only, accepted as implementation notes):** [6] Alerts lacks SNS / Budgets, [8] lacks
  schema migrations, slide 1 refresh-trigger note (one completion event, not per S3 file), "Model drift monitoring"
  label without a mechanism.
* **Read-only audit 4 Dec (profile 844560740667, developer role):**
  * Created by infra on 3 Dec: SQS `…-dev-optimization-runs` + `-dlq` (KMS, 6 min visibility, max receive 3, 14 days –
    correct); SNS `…-dev-mmm-alerts` (KMS, 14 email subs, 13 pending; topic policy only sns.amazonaws.com – wrong);
    optimizer task definition rev 1 (4 vCPU / 16 GB / 50 GiB, image dev/mmmplatform-optimizer:latest,
    `SSM_PREFIX=/mmmplatform/dev`); optimizer task role (uploads + models read, results write, Registry read, KMS –
    correct; extra rds-db:connect and ssm on /mmmplatform/dev/*); optimizer SG `sg-05868c5de1ee4e5fb` (443 only –
    correct); empty duplicate ECR repo `dev/optimizer`.
  * Backend task role: only ECS Exec inline policy added. Everything else in changes items 3–15 still pending.
  * Not created: Lambdas, Step Functions, RDS / Proxy / subnet group, ACM, HTTPS listeners, SSM params, Budgets,
    alarms, dashboard, EventBridge rule, SageMaker pipeline.
* **`updated_service list.docx` (edited with `%TEMP%\apply_v12_service_list.py`; backup
  `%TEMP%\updated_service_list_before_v12.docx`):** all old blue reset to black; v12 changes in blue. Added:
  data-quality publisher task (item 7) + role + SG, EventBridge rule role, item 17 EventBridge rule
  `…-dev-gold-refresh` (targets SageMaker pipeline + DQ publisher), Gold data access token secret, SSM
  `okta/client_id`, `okta/audience`, `sagemaker/pipeline_name`, prefix note `/mmm/dev/`. Removed: Okta client
  secret (SPA + PKCE, item 9 rewritten with the five `mmm-` groups), optimizer DB access (role + SG). Publisher marks
  failed runs; RDS stores DQ metrics; new alarms (pipeline failed, DQ task failed); created items marked "created".
* **`existing_resources_changes.docx` (rebuilt from `build_changes.py`; backup
  `%TEMP%\existing_resources_changes_before_v12.docx`):** v9 blue reset; v12 blue: item 1 SCP also processing jobs +
  SageMaker pipeline permissions; item 4 StartPipelineExecution + keep Registry read, ECS Exec noted; item 6 DQ task
  definition; item 10 DQ / EventBridge roles + SNS delivery blocked until fixed; **new section 4 (items 17–20)**:
  optimizer role (remove rds-db:connect, SSM → /mmm/dev/*), optimizer task definition (SSM_PREFIX), SNS topic policy
  (cloudwatch / events / budgets) + confirm subscriptions, remove ECR `dev/optimizer`. 20 items total.
* **Scans 4 Dec:** both documents 0 hits for databricks / iceberg / bedrock / release 2 / agentcore / staging / v9 /
  v10 / v11; "client secret" appears only as "no client secret".
* **Okta (4 Dec):** mail drafted to the Okta team – configure trusted origin, localhost (if allowed), custom
  authorization server + access policy, the five `mmm-` groups, groups claim in the access token, test users; share
  issuer, audience, scope name, uid / email / name claims, Okta domain, token / refresh / session / MFA, global
  logout, AD-synced groups, business-unit access, logging restrictions. Okta needs only the app URL (not the ALB);
  infra only stores issuer / client ID / audience in SSM.
* **Next:** send both documents to infra; chase SCP exception (GICT-AI-CG), Okta replies, single-cluster decision.
