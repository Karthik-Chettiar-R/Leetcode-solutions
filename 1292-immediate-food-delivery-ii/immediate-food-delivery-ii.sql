-- Write your PostgreSQL query statement below
SELECT ROUND(COUNT(CASE WHEN t2.order_date = t2.customer_pref_delivery_date THEN 1 END)::NUMERIC * 100 / 
COUNT(t2.delivery_id),2) AS immediate_percentage FROM (SELECT DISTINCT ON (t1.customer_id) t1.customer_id ,t1.delivery_id , t1.order_date, t1.customer_pref_delivery_date FROM Delivery t1 ORDER BY t1.customer_id,t1.order_date ASC) t2