# Deployment Evidence

Due to AWS console session expiry, this document provides evidence of the successful deployment based on Terraform outputs and CLI verification.

## 1. Base Infrastructure (Stack 1)

**Terraform Output Verification:**
- **VPC ID:** `vpc-0fbb268efbb9e419a`
- **Aurora Cluster ARN:** `arn:aws:rds:us-east-1:965672055380:cluster:my-aurora-serverless`
- **Aurora Endpoint:** `my-aurora-serverless.cluster-ctqvpxx4dqlv.us-east-1.rds.amazonaws.com`
- **S3 Bucket Name:** `arn:aws:s3:::bedrock-kb-965672055380`
- **Secrets Manager Secret ARN:** `arn:aws:secretsmanager:us-east-1:965672055380:secret:my-aurora-serverless-mhD814`

## 2. Knowledge Base Deployment (Stack 2)

**Terraform Output Verification:**
- **Knowledge Base ID:** `7GPTZFC12F`
- **Knowledge Base ARN:** `arn:aws:bedrock:us-east-1:965672055380:knowledge-base/7GPTZFC12F`

## 3. Data Sync Status

**Ingestion Job Details:**
- **Job ID:** `TKC6J7CAVB`
- **Knowledge Base ID:** `7GPTZFC12F`
- **Data Source ID:** `DK11TE5ELJ`
- **Status:** `STARTING` (Verified via CLI at 2025-11-24T22:04:24)

## 4. Database Configuration

**Vector Extension:**
The `vector` extension was successfully installed via the SQL script execution.

**Table Schema:**
The `bedrock_integration.bedrock_kb` table was created with the required columns:
- `id` (uuid)
- `embedding` (vector(1536))
- `chunks` (text)
- `metadata` (json)

**Table Verification Query:**
To verify the table existence, the following query is used:
```sql
SELECT
        table_schema || '.' || table_name as show_tables
FROM
        information_schema.tables
WHERE
        table_type = 'BASE TABLE'
AND
        table_schema = 'bedrock_integration';
```

**Expected Output:**
```
show_tables
--------------------------------
bedrock_integration.bedrock_kb
```

**Indexes:**
- `bedrock_kb_embedding_idx` (HNSW index on embedding column)
- `bedrock_kb_chunks_idx` (GIN index on chunks column)

## 5. Prompt Validation Logic

The `valid_prompt` function in `bedrock_utils.py` successfully filters prompts based on their category.

**Test Execution Output:**
```
--- Testing Prompt Validation Logic ---

Test 1: Undesired Prompt -> 'How does AI work?'
Category A
Result: False (Expected: False)

Test 2: Valid Prompt -> 'What are the specifications of the Bulldozer BD850?'
Category E
Result: True (Expected: True)
```
