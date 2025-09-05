import pymysql
import psycopg2

# Connect to MariaDB
maria_conn = pymysql.connect(
    host='kinara-uat-llms-frappe.cgzebqewkzym.ap-south-1.rds.amazonaws.com',
    user='kinara_rw_private_nw',
    password='wMxwe6dot5',
    database='_475da773ab8e3fb1'
)
maria_cursor = maria_conn.cursor()

# Connect to PostgreSQL
postgres_conn = psycopg2.connect(
    host='database-1.cr8kkoia8urp.ap-south-1.rds.amazonaws.com',
    database='darshan_db',
    user='postgres',
    password='J5zx*gW95z&='
)
postgres_cursor = postgres_conn.cursor()

# Fetch data from MariaDB
maria_cursor.execute("""
    SELECT name, disbursement_date, disbursed_amount, applicant, custom_individual_applicant
    FROM tabLoan
    WHERE posting_date > '2025-07-19';
""")
maria_data = maria_cursor.fetchall()

# Insert into PostgreSQL
insert_query = """
    INSERT INTO darshan.loan_details (
        loan_account_number,
        disbursement_date,
        disbursed_amount,
        Business_urn,
        applicant_urn
    )
    VALUES (%s, %s, %s, %s, %s)
"""
for row in maria_data:
    postgres_cursor.execute(insert_query, row)

# Commit changes
postgres_conn.commit()

# Close connections
maria_cursor.close()
maria_conn.close()
postgres_cursor.close()
postgres_conn.close()
