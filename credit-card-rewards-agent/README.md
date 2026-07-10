

docker compose up -d

docker ps

Enter the container:

docker exec -it credit-card-db psql -U postgres

Connect:

\c credit_rewards;

Enable pgvector:

CREATE EXTENSION vector;

Verify:

SELECT * FROM pg_extension; --> if extension is created, it shows "vector"

docker exec -i credit-card-db psql -U postgres -d credit_rewards < database\schema.sql --> cmd to run in the command prompt to create the schema from the .sql file present in the database directory in the source code 

\dt --> to list all the tables
pip install -r requirements.txt


 public | card_documents    | table | postgres
 public | document_chunks   | table | postgres
 public | reward_rules      | table | postgres
 public | transfer_partne
 rs | table | postgres
 public | user_profiles  
    | table | postgres




DELETE FROM reward_rules;
DELETE FROM transfer_partners;

TRUNCATE TABLE card_documents CASCADE;
TRUNCATE TABLE document_chunks CASCADE;
TRUNCATE TABLE reward_rules CASCADE;
TRUNCATE TABLE transfer_partners CASCADE;
TRUNCATE TABLE user_profiles CASCADE;