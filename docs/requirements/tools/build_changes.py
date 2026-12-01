import docx
from docx.shared import Pt, Inches

SRC = r"C:\Users\yn\Downloads\Questionnaire MMM AWS Infra.docx"
DST = r"C:\Users\yn\Desktop\wbd_devops\wbd_mmm_devops\wbd-aws-devops\docs\requirements\existing_resources_changes.docx"

d = docx.Document(SRC)
body = d.element.body
for el in list(body):
    if not el.tag.endswith("sectPr"):
        body.remove(el)


def heading(text, level):
    d.add_paragraph(text, style=f"Heading {level}")


def item(num, title):
    p = d.add_paragraph()
    p.paragraph_format.space_before = Pt(8)
    p.add_run(f"{num}.\t{title}").bold = True


def sub(label, text):
    p = d.add_paragraph()
    p.paragraph_format.left_indent = Inches(0.5)
    p.paragraph_format.first_line_indent = Inches(-0.2)
    p.paragraph_format.space_after = Pt(2)
    p.add_run("o\t")
    if label:
        p.add_run(label + " ").bold = True
    p.add_run(text)


heading("MMM Platform – Changes to Existing AWS Resources (Dev)", 1)
p = d.add_paragraph()
p.add_run("Architecture v8 (WBD_MMM_Architecture_8.pptx) – Dev account aws-aicoe-mmmplatform-dev (844560740667), "
          "us-east-1. These resources already exist; the changes below align them with the architecture. Current state "
          "from a read-only check on 1 Dec 2026, after the infra team's SageMaker updates. New resources are in the separate document \"updated_service list\".").italic = True
p = d.add_paragraph()
p.add_run("Approval: ").bold = True
p.add_run("approved by the MMM project team (project owners). Infra team: please apply the changes as listed and let the "
          "project team know when done. Priority 1 items block the teams from running in AWS – please do them first.")

heading("1. Priority 1 – needed now", 2)

item(1, "SageMaker execution roles – mmmplatform-use1-vpc1-dev-sagemaker-developer-role, mmmplatform-use1-vpc1-dev-sagemaker-shared-role")
sub("Done:", "shared role – S3 read / write on dev-models and dev-training-data, iam:PassRole to sagemaker.amazonaws.com, "
    "ssm:GetParameter on /mmm/dev/*, lambda:InvokeFunction on the results publisher and the training job allow were "
    "added (inline policy mmmplatform-use1-vpc1-dev-sagemaker-shared-space-policy). No further change on this role.")
sub("Current:", "sagemaker:CreateTrainingJob is still explicitly denied by the organization policy (SCP) for both roles – "
    "the allow in the role has no effect while the SCP deny is in place.")
sub("Current:", "developer role mmmplatform-use1-vpc1-dev-sagemaker-developer-role – none of the above added (only MLflow "
    "and dev-mlflow-artifacts). The same permissions were added to the user role aws-aicoe-mmmplatform-dev-developer; "
    "Studio and the training jobs run with the SageMaker developer role, so they are needed on that role.")
sub("Change:", "organization policy (SCP) exception for sagemaker:CreateTrainingJob, DescribeTrainingJob, StopTrainingJob "
    "and AddTags on training-job/* for both SageMaker roles in account 844560740667. SageMaker endpoints stay denied – "
    "the architecture has none.")
sub("Change:", "mmmplatform-use1-vpc1-dev-sagemaker-developer-role – add the same statements as the shared role: S3 read / "
    "write on mmmplatform-use1-vpc1-dev-models and mmmplatform-use1-vpc1-dev-training-data; iam:PassRole on both "
    "SageMaker roles to sagemaker.amazonaws.com; ssm:GetParameter / GetParameters on /mmm/dev/*; lambda:InvokeFunction "
    "on mmmplatform-use1-vpc1-dev-results-publisher; sagemaker:CreateTrainingJob, DescribeTrainingJob, StopTrainingJob, "
    "AddTags on training-job/*. (KMS on the data key is already allowed.)")

item(2, "SageMaker domain – d-nsrrlr98oqfb")
sub("Current:", "not changed since 23 Nov – idle shutdown not set; DefaultSpaceSettings empty (DefaultUserSettings "
    "already has the developer role and sg-0f316f6a2c56bc306).")
sub("Change:", "idle shutdown for JupyterLab and Code Editor – enabled, 60 minutes.")
sub("Change:", "DefaultSpaceSettings – execution role mmmplatform-use1-vpc1-dev-sagemaker-developer-role, security group "
    "sg-0f316f6a2c56bc306.")

item(3, "CodeBuild projects – mmmplatform-use1-vpc1-dev-codebuild-mmmplatform-backend / -frontend")
sub("Current:", "privileged mode off – Docker image builds fail.")
sub("Change:", "enable privileged mode on both projects.")

item(4, "ECS backend task role – mmmplatform-use1-vpc1-dev-ecs-backend-task-role")
sub("Current:", "generic template – secrets, SSM, SQS, sagemaker:*, DynamoDB, Textract, Comprehend, Rekognition, "
    "Transcribe, MediaConvert, SES, sns:*, cloudwatch:*; no S3 and no Step Functions.")
sub("Change – add:", "S3 read / write on dev-uploads and dev-results, read on dev-models; states:StartExecution and "
    "DescribeExecution on the optimization state machine; rds-db:connect through the RDS Proxy.")
sub("Change – remove:", "DynamoDB, Textract, Comprehend, Rekognition, Transcribe, MediaConvert, SES, the other AI "
    "service permissions, sns:*, cloudwatch:*, iam:CreateServiceLinkedRole (not used by the application).")

item(5, "ECS task execution roles – mmmplatform-use1-vpc1-dev-ecs-backend-ecs-task-exec-role / -frontend-ecs-task-exec-role")
sub("Current:", "AmazonECSTaskExecutionRolePolicy only.")
sub("Change:", "add secretsmanager:GetSecretValue on /mmmplatform-use1-vpc1/dev/* and kms:Decrypt on the data key, so "
    "secrets can be injected through the task definitions.")

heading("2. Priority 2 – with the new resources", 2)

item(6, "CodePipeline – mmmplatform-use1-vpc1-dev-codepipeline-mmmplatform-backend")
sub("Current:", "stages Source → Build → Deploy (ECS).")
sub("Change:", "add a stage after Build that runs the new CodeBuild project mmmplatform-use1-vpc1-dev-codebuild-mmmplatform-lambdas "
    "(two Lambdas and the migrate task).")

item(7, "Security group – mmmplatform-use1-vpc1-dev-ecs-backend-tier (sg-0fc50122ca729f500)")
sub("Current:", "outbound only 80 and 443 – the API and migrate task can't reach the database.")
sub("Change:", "add outbound 5432 to the new rds-proxy security group.")

item(8, "ECS services – mmmplatform-use1-vpc1-dev-ecs-backend / -frontend")
sub("Current:", "deployment circuit breaker off.")
sub("Change:", "enable the deployment circuit breaker with automatic rollback on both services.")

item(9, "ALB listeners – mmmplatform-dev-ecs-frontend-alb / mmmplatform-dev-ecs-backend-alb")
sub("Current:", "HTTP 80 listeners forwarding to the target groups.")
sub("Change:", "once the HTTPS 443 listeners exist, change the HTTP 80 listeners to redirect to 443.")

item(10, "KMS key policy – alias/mmmplatform-use1-vpc1-dev-key-alias")
sub("Current:", "grants only CloudWatch Logs, log delivery and Auto Scaling.")
sub("Change:", "allow cloudwatch.amazonaws.com, events.amazonaws.com and budgets.amazonaws.com to use the key (kms:GenerateDataKey*, "
    "kms:Decrypt) for the encrypted SNS alerts topic.")
sub("Change:", "allow the new Lambda, Step Functions, optimizer, migrate and RDS Proxy roles to use the key.")

item(11, "Secrets Manager – /mmmplatform-use1-vpc1/dev/mmmplatform-db-creds")
sub("Current:", "rotation off.")
sub("Change:", "once RDS exists, store its credentials in this secret and enable rotation every 30 days.")

item(12, "Developer role – aws-aicoe-mmmplatform-dev-developer")
sub("Current:", "ReadOnlyAccess plus inline policy mmmplatform-developer-policy, which already allows S3 on the Dev "
    "buckets (including dev-uploads), states:StartExecution / DescribeExecution, codepipeline:RetryStageExecution and "
    "codebuild:StartBuild. Still missing: starting pipelines, connecting to containers, stopping runs, sending test "
    "messages and database access.")
sub("Change – add:", "codepipeline:StartPipelineExecution on the Dev pipelines; ecs:ExecuteCommand and ecs:UpdateService "
    "on the Dev ECS services; states:StopExecution on the optimization state machine; sqs:SendMessage and PurgeQueue on "
    "the Dev queues; ssm:StartSession on the database bastion (document AWS-StartPortForwardingSessionToRemoteHost).")

heading("3. Priority 3 – clean-up", 2)

item(13, "Amazon S3")
sub("Change:", "mmmplatform-use1-vpc1-logs – enable versioning (keep SSE-S3 encryption – ALB access logs need it).")
sub("Change:", "mmmplatform-use1-vpc1-dev-uploads – add lifecycle rules: expire objects after 90 days, expire noncurrent "
    "versions after 30 days (the existing abort-incomplete-uploads rule stays).")
sub("Remove:", "mmmplatform-use1-vpc1-dev-glue-assets – Glue is not used.")

item(14, "ECS frontend task role – mmmplatform-use1-vpc1-dev-ecs-frontend-task-role")
sub("Current:", "same generic template as the backend role.")
sub("Change:", "reduce to CloudWatch Logs and reading its own secrets / parameters; remove SQS, DynamoDB, the AI and "
    "media service permissions, SES, sns:*, cloudwatch:*, iam:PassRole.")

item(15, "SageMaker execution roles – managed policy")
sub("Change:", "replace AmazonSageMakerFullAccess with a scoped policy (Studio, training, processing, Model Registry, "
    "MLflow, the project buckets) once the modelling flow is running.")

d.save(DST)
print("saved", DST)

