-- Write your PostgreSQL query statement below
SELECT 

TO_CHAR(t1.trans_date,'YYYY-MM') 
AS month,

t1.country,

COUNT(t1.id) AS trans_count,

COUNT(CASE WHEN t1.state = 'approved' THEN t1.id END)  
AS approved_count,

COALESCE(SUM(t1.amount),0) 
AS trans_total_amount,

COALESCE(SUM(CASE WHEN t1.state ='approved' THEN t1.amount END),0)
AS approved_total_amount

from transactions t1

Group BY TO_CHAR(t1.trans_date,'YYYY-MM'),t1.country


