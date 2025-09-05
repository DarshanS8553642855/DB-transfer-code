import pymysql
try:    

    maria_conn = pymysql.connect(
    host='kinara-uat-llms-frappe.cgzebqewkzym.ap-south-1.rds.amazonaws.com',
    user='kinara_rw_private_nw',
    password='wMxwe6dot5',
    database='_475da773ab8e3fb1'
)

    print("Connection successful!")
except pymysql.MySQLError as e:
    print("Connection failed!")
    print("Error:", e)

finally:
    # Close connection if it was opened
    if 'maria_conn' in locals() and maria_conn.open:
        maria_conn.close()