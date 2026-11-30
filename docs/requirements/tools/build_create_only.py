import shutil
import docx
from docx.shared import Pt, Inches

SRC = r"C:\Users\yn\Downloads\Questionnaire MMM AWS Infra.docx"
DST = r"C:\Users\yn\Desktop\wbd_devops\wbd_mmm_devops\wbd-aws-devops\docs\requirements\updated_service list.docx"

shutil.copyfile(SRC, DST)
d = docx.Document(DST)
T = d.tables


def set_cell(ti, ri, text):
    cell = T[ti].rows[ri].cells[1]
    paras = cell.paragraphs
    first = paras[0]
    for extra in paras[1:]:
        extra._p.getparent().remove(extra._p)
    runs = first.runs
    if runs:
        base = runs[0]
        for r in runs[1:]:
            r._r.getparent().remove(r._r)
        base.text = ""
    else:
        base = first.add_run("")
    for i, line in enumerate(text.split("\n")):
        if i:
            base.add_break()
        base.add_text(line)


# ---- 1. Accounts, environments, regions
set_cell(0, 4, "AWS DEV (Non-Prod): aws-aicoe-mmmplatform-dev (844560740667) – this document covers Dev only\n"
               "AWS Prod: aws-aicoe-mmmplatform-prod – not in this document")
set_cell(1, 1, "Yes – this document")
set_cell(1, 2, "Not in this document")
set_cell(1, 5, "Not in this document")
set_cell(2, 2, "Yes – us-east-1 (N. Virginia)")

# ---- 3. Application resources
set_cell(4, 1, "Attached – WBD_MMM_Architecture_8.pptx (slide 1: modelling on SageMaker; slide 2: planner application)")
set_cell(4, 9, "Yes – WBD Okta (SSO sign-in), GitHub wcet-enterprise-tech (CodePipeline connection)")
set_cell(5, 1, "Existing VPC – vpc-00bec150f210445c5 (mmmplatform-use1-vpc1), built by WBD infra")
set_cell(5, 2, "Existing: 10.52.0.0/16 (app subnets) and 10.61.252.0/24 (public and database subnets)")
set_cell(5, 3, "Existing, per AZ (us-east-1a / 1b): public /27 (NAT gateways); app-private /20 (internal ALB, ECS, "
               "Lambda, SageMaker); db-private /27 (RDS)")
set_cell(5, 4, "Existing ranges are enough for Dev")
set_cell(6, 1, "No – WBD connectivity already in place through the virtual private gateway vgw-0e3a7b105e4d6d3c1")
set_cell(6, 2, "No – uses the existing WBD connectivity (virtual private gateway)")
set_cell(6, 3, "No – uses the existing WBD connectivity (virtual private gateway)")
set_cell(7, 1, "WBD corporate / VPN ranges 10.0.0.0/8 (already allowed on the existing ALB security groups)")
set_cell(3, 4, "WBD internal security standards; data classification Confidential; encryption at rest (AWS KMS) and in "
               "transit (TLS 1.2+); audit logging through the WBD organization CloudTrail; no PCI / HIPAA data")
set_cell(29, 2, "<contacts> – provided by the project team")
set_cell(34, 2, "Dev: low – development and testing only")
set_cell(34, 3, "Dev: business hours (development and testing)")
set_cell(9, 1, "Multi-AZ subnets, ALB and ECS (us-east-1a, us-east-1b); RDS single-AZ in Dev")
set_cell(12, 1, "N/A – no application EC2. Security groups for Lambda, RDS and the optimizer task (see section 13)")
set_cell(12, 2, "No")
set_cell(13, 1, "ALB (internal) – existing frontend and backend ALBs")
set_cell(13, 2, "Yes – ECS service auto scaling, CPU target 60 % (existing)")
set_cell(13, 3, "To be created – ACM certificates for mmm-dev.<wbd-domain> and mmm-api-dev.<wbd-domain>, HTTPS 443 listeners")

# ---- 3.4 Lambda
set_cell(14, 1, "To be created (Dev): mmmplatform-use1-vpc1-dev-run-dispatcher, mmmplatform-use1-vpc1-dev-results-publisher")
set_cell(14, 3, "Run dispatcher 256 MB; results publisher 512 MB")
set_cell(14, 4, "Run dispatcher 60; results publisher 120 (up to 900)")
set_cell(14, 5, "Non-secret settings only (queue URL, state machine ARN, bucket names, SSM parameter names, RDS Proxy "
                "endpoint); secrets read at runtime from Secrets Manager")
set_cell(14, 7, "Yes – app-private subnets (subnet-05b2037ede361662c, subnet-05c793c0c63df1564)")
set_cell(15, 2, "No")
set_cell(15, 3, "No – Step Functions invokes the results publisher")
set_cell(15, 4, "Yes – optimization run queue triggers the run dispatcher")
set_cell(15, 5, "No – SNS is used only for alert notifications")
set_cell(15, 7, "Yes – optimization workflow invokes the results publisher")
set_cell(15, 8, "No")
set_cell(16, 1, "To be created (Dev): mmmplatform-use1-vpc1-dev-optimization (application async runs)")
set_cell(16, 3, "Optimization 1 hour")
set_cell(16, 6, "Task (ECS RunTask .sync, Lambda invoke), Choice, Pass, Wait (no Map)")
set_cell(17, 1, "Existing buckets are used (uploads, results, models, mlflow-artifacts, artifacts, logs) – no new bucket")
set_cell(17, 4, "To create – Secrets Manager: Okta OIDC client secret. Parameter Store /mmm/dev/: images/sagemaker-training, "
                "okta/issuer, optimization/max_concurrent_runs, ecs/optimizer_task_definition")
set_cell(18, 1, "Dev 90")
set_cell(18, 4, "SQS – dead-letter queue on the optimization run queue (to be created)")

# ---- 3.6 ECS
set_cell(20, 2, "Existing clusters. New task definitions: optimizer and migrate (run in the backend cluster)")
set_cell(21, 1, "To create: optimizer task 4 vCPU / 16 GB, 50 GiB ephemeral storage; migrate task 0.25 vCPU / 0.5 GB")
set_cell(21, 3, "Injected from Secrets Manager / Parameter Store through the task definition")
set_cell(21, 4, "To create: optimizer and migrate task roles")
set_cell(22, 1, "Optimizer: no service – one task per run (started by Step Functions)")
set_cell(22, 2, "Existing for the API and UI services")
set_cell(22, 4, "Rolling")
set_cell(23, 1, "Existing: dev/mmmplatform-backend, dev/mmmplatform-frontend, dev/mmmplatform-optimizer, "
                "dev/mmmplatform-sagemaker-training – no new repository")
set_cell(23, 2, "Yes – provided by the project team (application, modelling and DevOps)")
set_cell(23, 3, "Container port 80; to create: ALB HTTPS 443 listener (ACM)")
set_cell(24, 1, "App-private subnets (subnet-05b2037ede361662c, subnet-05c793c0c63df1564)")
set_cell(24, 2, "To create: optimizer task, run dispatcher Lambda, results publisher Lambda, RDS, RDS Proxy (section 13)")

# ---- 4. Database
set_cell(25, 1, "RDS PostgreSQL with RDS Proxy – to be created")
set_cell(25, 2, "PostgreSQL 16 (latest minor)")
set_cell(25, 3, "Dev: db.t4g.medium")
set_cell(25, 4, "Dev: gp3 50 GiB, storage autoscaling up to 200 GiB")
set_cell(25, 5, "Dev: 7 days point-in-time restore")
set_cell(25, 6, "Dev: No")
set_cell(25, 7, "Yes – KMS data key alias/mmmplatform-use1-vpc1-dev-key-alias")
set_cell(25, 8, "PostgreSQL 5432 only from the RDS Proxy / application security groups; TLS required; db-private subnets "
                "(subnet-0e724dd1647480b6f, subnet-02cbb4a6f98607d77). Credentials: existing secret mmmplatform-db-creds")

# ---- 5-12
set_cell(26, 2, "Dev: mmm-dev.<wbd-domain> (UI) and mmm-api-dev.<wbd-domain> (API)")
set_cell(26, 3, "CNAME in WBD internal DNS to the internal frontend and backend ALB DNS names")
set_cell(27, 1, "HTTPS 443 to the internal ALBs from WBD ranges; no inbound from the internet")
set_cell(27, 2, "HTTPS 443 through the NAT gateways to Okta, GitHub and AWS services")
set_cell(27, 3, "443 (ALB), 5432 (applications / RDS Proxy to RDS)")
set_cell(28, 1, "Dev: environment rebuild 4 hours; failed deployment 10 minutes (redeploy the previous version)")
set_cell(33, 2, "Feature branches merged to the dev branch by pull request (review by the project team); the dev branch "
                "deploys to Dev automatically")
set_cell(33, 5, "Redeploy the previous image / task definition revision; RDS snapshot before database migrations")
set_cell(28, 2, "Dev: database 5 minutes or less (point-in-time restore)")
set_cell(28, 3, "No")
set_cell(28, 4, "Dev: RDS automated backups 7 days")
set_cell(29, 1, "To be created: mmmplatform-use1-vpc1-dev-mmm-alerts (KMS encrypted) for CloudWatch alarms and AWS Budgets")
set_cell(29, 3, "No – email through SNS")
set_cell(30, 1, "Yes – one MMM Dev dashboard (to be created)")
set_cell(30, 2, "Yes – OptimizeDurationMs, ExpiredRunRequests, ResultsPublished, ModelDrift")
set_cell(30, 3, "CloudWatch Logs")
set_cell(33, 1, "GitHub: https://github.com/wcet-enterprise-tech/aicoe-mmm-platform-frontend\n"
                "https://github.com/wcet-enterprise-tech/aicoe-mmm-platform-backend\n"
                "https://github.com/wcet-enterprise-tech/aicoe-mmm-platform-modelling (to be created)")
set_cell(33, 3, "CodeBuild – lint and unit tests, Docker build, ECR scan on push, push to ECR, deploy to ECS / update "
                "SSM image parameter")
set_cell(33, 4, "Automated to Dev on push to the dev branch")
set_cell(33, 7, "ECR (container images); S3 mmmplatform-use1-vpc1-dev-artifacts (pipeline artifacts, Lambda packages)")
set_cell(35, 1, "N/A")
set_cell(35, 2, "No for Dev")
set_cell(35, 3, "No for Dev")
set_cell(35, 4, "No for Dev")

anchor = d.paragraphs[2]
note = anchor.insert_paragraph_before()
r = note.add_run("Version: Architecture v8 (WBD_MMM_Architecture_8.pptx) – Dev environment only. "
                 "Section 13 lists only the AWS resources that don't exist yet in the Dev account and must be created "
                 "(read-only check, 30 Nov 2026). Changes to existing resources are in the separate document "
                 "\"existing_resources_changes\". All resources and settings are decided and approved by the MMM "
                 "project team (project owners); the infra team creates them as listed.")
r.italic = True


def heading(text, level):
    d.add_paragraph(text, style=f"Heading {level}")


def item(num, title):
    p = d.add_paragraph()
    p.paragraph_format.space_before = Pt(8)
    p.add_run(f"{num}.\t{title}").bold = True


def sub(text):
    p = d.add_paragraph()
    p.paragraph_format.left_indent = Inches(0.5)
    p.paragraph_format.first_line_indent = Inches(-0.2)
    p.paragraph_format.space_after = Pt(2)
    p.add_run("o\t" + text)


heading("13. New AWS Resources to Create – Dev (Architecture v8)", 2)
p_ap = d.add_paragraph()
p_ap.add_run("Approval: ").bold = True
p_ap.add_run("approved by the MMM project team (project owners). Infra team: please create the resources below as listed "
             "and share the created names / ARNs with the project team. Any change to this list comes from the project team.")
d.add_paragraph("Account aws-aicoe-mmmplatform-dev (844560740667), us-east-1, VPC vpc-00bec150f210445c5, resource prefix "
                "mmmplatform-use1-vpc1-dev-. Use the existing KMS data key alias/mmmplatform-use1-vpc1-dev-key-alias "
                "for encryption.")

heading("13.1 Shared foundation", 3)

item(1, "IAM roles")
sub("run-dispatcher Lambda role: SQS receive / delete on the optimization queue, kms:Decrypt on the data key, "
    "states:StartExecution on the optimization state machine, ssm:GetParameter on /mmm/dev/optimization/*, VPC access, "
    "CloudWatch Logs.")
sub("results-publisher Lambda role: read dev-models and dev-results, connect to RDS (RDS Proxy), read its secret, "
    "VPC access, CloudWatch Logs.")
sub("optimization Step Functions role: ecs:RunTask, iam:PassRole for the optimizer roles, lambda:InvokeFunction for "
    "the results publisher, EventBridge managed rule for .sync, CloudWatch Logs, X-Ray.")
sub("optimizer ECS task role: read dev-models and the SageMaker Model Registry, write dev-results, connect to RDS.")
sub("migrate ECS task role: read the database secret, connect to RDS.")
sub("RDS Proxy role: read the database secret (mmmplatform-db-creds) and decrypt with the data key.")
sub("modelling CodeBuild role: ECR push to dev/mmmplatform-sagemaker-training and dev/mmmplatform-optimizer, "
    "ssm:PutParameter on /mmm/dev/images/*, ecs:RegisterTaskDefinition, CloudWatch Logs, artifacts bucket.")
sub("lambdas CodeBuild role: lambda:UpdateFunctionCode / PublishVersion on the two Lambdas, ecs:RegisterTaskDefinition "
    "and ecs:RunTask for the migrate task, iam:PassRole on the migrate and execution roles, artifacts bucket, CloudWatch Logs.")
sub("database bastion instance role: AmazonSSMManagedInstanceCore (Session Manager only).")

item(2, "Networking")
sub("RDS DB subnet group on the db-private subnets subnet-0e724dd1647480b6f and subnet-02cbb4a6f98607d77.")

item(3, "Security groups")
sub("rds: inbound 5432 from the rds-proxy and bastion groups.")
sub("rds-proxy: inbound 5432 from the existing backend-tier group (API and migrate task), the two Lambda groups, the "
    "optimizer group and the bastion group.")
sub("run-dispatcher Lambda: outbound 443 only.")
sub("results-publisher Lambda: outbound 443 and 5432 to rds-proxy.")
sub("optimizer task: outbound 443 and 5432 to rds-proxy.")
sub("database bastion: no inbound; outbound 443 (Session Manager) and 5432 to rds and rds-proxy.")

item(4, "AWS Secrets Manager")
sub("Okta OIDC client secret for the application sign-in (/mmmplatform-use1-vpc1/dev/okta-client), KMS data key.")

item(5, "AWS Systems Manager Parameter Store")
sub("/mmm/dev/images/sagemaker-training – current training image URI (updated by the modelling pipeline).")
sub("/mmm/dev/okta/issuer – Okta issuer URL.")
sub("/mmm/dev/optimization/max_concurrent_runs – limit of parallel optimization runs (10).")
sub("/mmm/dev/ecs/optimizer_task_definition – current optimizer task definition ARN.")

heading("13.2 Modelling (slide 1)", 3)

item(6, "AWS Lambda – results publisher")
sub("mmmplatform-use1-vpc1-dev-results-publisher – Python 3.12, 512 MB, 120 s timeout, app-private subnets, "
    "security group from item 3, role from item 1. Writes predictions, lift, evaluation and run results from S3 to RDS "
    "for the UI. Invoked by the optimization workflow (item 12) and after model training.")

heading("13.3 Application (slide 2)", 3)

item(7, "Amazon ECS task definitions")
sub("Optimizer task (model summarizer, optimizer, simulation) – Fargate, 4 vCPU / 16 GB, 50 GiB ephemeral storage, "
    "image dev/mmmplatform-optimizer, runs in the backend cluster, started by Step Functions (no service), optimizer "
    "security group, execution role: existing mmmplatform-use1-vpc1-dev-ecs-backend-ecs-task-exec-role.")
sub("Migrate task (database schema migrations) – Fargate, 0.25 vCPU / 0.5 GB, image dev/mmmplatform-backend, existing "
    "backend-tier security group, execution role: existing backend task execution role.")

item(8, "ACM certificate, HTTPS listeners and DNS")
sub("ACM certificates for mmm-dev.<wbd-domain> (frontend ALB) and mmm-api-dev.<wbd-domain> (backend ALB).")
sub("HTTPS 443 listeners (TLS 1.2+) on the two internal ALBs, forwarding to the existing target groups.")
sub("WBD internal DNS CNAMEs: mmm-dev.<wbd-domain> → frontend ALB, mmm-api-dev.<wbd-domain> → backend ALB.")

item(9, "Okta application (WBD identity team)")
sub("Okta OIDC application for MMM Dev (redirect URI on https://mmm-dev.<wbd-domain>), groups for planners and "
    "administrators, MFA through the WBD Okta sign-on policy.")

item(10, "Amazon RDS for PostgreSQL and RDS Proxy")
sub("RDS PostgreSQL 16 – db.t4g.medium, gp3 50 GiB (autoscaling to 200 GiB), single-AZ, KMS data key, 7-day backups, "
    "deletion protection, Performance Insights, parameter group with rds.force_ssl = 1, PostgreSQL logs to CloudWatch, "
    "DB subnet group from item 2. Credentials: existing secret mmmplatform-db-creds.")
sub("RDS Proxy – TLS required, IAM authentication, role from item 1, for the API, Lambdas and optimizer.")
sub("Database access for the backend developers: a small SSM-managed bastion (t4g.nano, no inbound ports, Session "
    "Manager port forwarding to 5432).")
sub("Stores plans, runs, allocations, predictions, lift and evaluation results for the UI.")

item(11, "Amazon SQS")
sub("mmmplatform-use1-vpc1-dev-optimization-runs – standard queue, KMS encrypted, visibility timeout 6 minutes.")
sub("mmmplatform-use1-vpc1-dev-optimization-runs-dlq – dead-letter queue (max receive 3, retention 14 days).")

item(12, "AWS Lambda – run dispatcher and AWS Step Functions")
sub("mmmplatform-use1-vpc1-dev-run-dispatcher – Python 3.12, 256 MB, 60 s, SQS trigger (item 11), reserved "
    "concurrency 2, app-private subnets; starts the optimization workflow.")
sub("Step Functions mmmplatform-use1-vpc1-dev-optimization – Standard, 1 hour timeout; runs the optimizer ECS task, "
    "then the results publisher; retries with backoff; failure states; logging to CloudWatch; X-Ray on.")

heading("13.4 Operations and CI/CD", 3)

item(13, "Amazon SNS")
sub("mmmplatform-use1-vpc1-dev-mmm-alerts – KMS encrypted, email subscriptions for <contacts>; target for all alarms, "
    "the EventBridge rule and the budget. Topic policy allows cloudwatch.amazonaws.com, events.amazonaws.com and "
    "budgets.amazonaws.com to publish.")

item(14, "Amazon CloudWatch")
sub("Log groups (90 days): both Lambdas, the optimization state machine, the optimizer and migrate tasks, RDS "
    "PostgreSQL logs.")
sub("Alarms: ALB 5xx and unhealthy targets; ECS service running below desired; SQS dead-letter messages > 0 and oldest "
    "message age; Lambda errors; Step Functions failed executions; RDS CPU, free storage and connections; results "
    "publish failed; model drift (custom metric ModelDrift, namespace MMM/Dev).")
sub("One dashboard mmmplatform-use1-vpc1-dev-mmm (ALB / ECS, optimization runs, RDS, SageMaker training).")
sub("EventBridge rule mmmplatform-use1-vpc1-dev-sagemaker-job-failed – SageMaker training / processing job state change "
    "to Failed or Stopped → SNS topic (item 13). This is how the training job failed alert is raised.")

item(15, "AWS CodePipeline and AWS CodeBuild")
sub("Modelling pipeline for aicoe-mmm-platform-modelling (branch dev) with its CodeBuild project (privileged mode for "
    "Docker) – builds the training and optimizer images, pushes to ECR, updates /mmm/dev/images/sagemaker-training "
    "and registers a new optimizer task definition. Uses the existing GitHub connection and artifacts bucket.")
sub("CodeBuild project mmmplatform-use1-vpc1-dev-codebuild-mmmplatform-lambdas – packages and deploys the two Lambdas, "
    "registers and runs the migrate task (run from the backend pipeline).")

item(16, "AWS Budgets")
sub("Monthly Dev budget with alerts at 80 % and 100 % to the SNS topic (item 13).")

d.save(DST)
print("saved", DST)

