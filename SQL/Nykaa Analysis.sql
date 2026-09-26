SELECT COUNT(*) AS Total_Rows
FROM Nykaa;


SELECT
    COLUMN_NAME,
    DATA_TYPE
FROM INFORMATION_SCHEMA.COLUMNS
WHERE TABLE_NAME = 'Nykaa'
ORDER BY ORDINAL_POSITION;


SELECT
    Order_ID,
    COUNT(*) AS Duplicate_Count
FROM Nykaa
GROUP BY Order_ID
HAVING COUNT(*) > 1;


SELECT
    SUM(CASE WHEN Order_ID IS NULL THEN 1 ELSE 0 END) AS Missing_Order_ID,
    SUM(CASE WHEN Order_Date IS NULL THEN 1 ELSE 0 END) AS Missing_Order_Date,
    SUM(CASE WHEN Customer_ID IS NULL THEN 1 ELSE 0 END) AS Missing_Customer_ID,
    SUM(CASE WHEN Product_ID IS NULL THEN 1 ELSE 0 END) AS Missing_Product_ID,
    SUM(CASE WHEN Category IS NULL THEN 1 ELSE 0 END) AS Missing_Category,
    SUM(CASE WHEN Brand IS NULL THEN 1 ELSE 0 END) AS Missing_Brand,
    SUM(CASE WHEN Selling_Price IS NULL THEN 1 ELSE 0 END) AS Missing_Selling_Price,
    SUM(CASE WHEN Sales_Amount IS NULL THEN 1 ELSE 0 END) AS Missing_Sales
FROM Nykaa;


SELECT
    COUNT(*) AS Total_Records,
    COUNT(DISTINCT Order_ID) AS Total_Orders,
    COUNT(DISTINCT Customer_ID) AS Total_Customers,
    COUNT(DISTINCT Product_ID) AS Total_Products,
    COUNT(DISTINCT Brand) AS Total_Brands,
    COUNT(DISTINCT Category) AS Total_Categories
FROM Nykaa;


SELECT
    SUM(Sales_Amount) AS Total_Sales
FROM Nykaa;


SELECT
    SUM(Quantity) AS Total_Units_Sold
FROM Nykaa;


SELECT
    SUM(Sales_Amount) /
    COUNT(DISTINCT Order_ID) AS Average_Order_Value
FROM Nykaa;


SELECT
    COUNT(DISTINCT CASE
        WHEN Order_Status = 'Returned'
        THEN Order_ID
    END) * 100.0
    / COUNT(DISTINCT Order_ID) AS Return_Rate
FROM Nykaa;


SELECT
    AVG(Rating) AS Average_Rating
FROM Nykaa;



SELECT
    COUNT(DISTINCT CASE
        WHEN Order_Status = 'Cancelled'
        THEN Order_ID
    END) * 100.0
    / COUNT(DISTINCT Order_ID) AS Cancellation_Rate
FROM Nykaa;


SELECT
    YEAR(Order_Date) AS Sales_Year,
    MONTH(Order_Date) AS Sales_Month,
    DATENAME(MONTH, Order_Date) AS Month_Name,
    SUM(Sales_Amount) AS Total_Sales,
    COUNT(DISTINCT Order_ID) AS Total_Orders,
    SUM(Quantity) AS Units_Sold
FROM Nykaa
GROUP BY
    YEAR(Order_Date),
    MONTH(Order_Date),
    DATENAME(MONTH, Order_Date)
ORDER BY
    Sales_Year,
    Sales_Month;



SELECT
    Category,
    SUM(Sales_Amount) AS Total_Sales,
    COUNT(DISTINCT Order_ID) AS Total_Orders,
    SUM(Quantity) AS Units_Sold,
    AVG(Rating) AS Average_Rating
FROM Nykaa
GROUP BY Category
ORDER BY Total_Sales DESC;


SELECT TOP 10
    Brand,
    SUM(Sales_Amount) AS Total_Sales,
    COUNT(DISTINCT Order_ID) AS Total_Orders,
    SUM(Quantity) AS Units_Sold,
    AVG(Rating) AS Average_Rating
FROM Nykaa
GROUP BY Brand
ORDER BY Total_Sales DESC;



SELECT TOP 10
    Product_ID,
    Product_Name,
    SUM(Sales_Amount) AS Total_Sales,
    SUM(Quantity) AS Units_Sold,
    AVG(Rating) AS Average_Rating
FROM Nykaa
GROUP BY
    Product_ID,
    Product_Name
ORDER BY Total_Sales DESC;



SELECT
    State,
    SUM(Sales_Amount) AS Total_Sales,
    COUNT(DISTINCT Order_ID) AS Total_Orders,
    COUNT(DISTINCT Customer_ID) AS Total_Customers
FROM Nykaa
GROUP BY State
ORDER BY Total_Sales DESC;


SELECT
    City,
    State,
    SUM(Sales_Amount) AS Total_Sales,
    COUNT(DISTINCT Order_ID) AS Total_Orders
FROM Nykaa
GROUP BY
    City,
    State
ORDER BY Total_Sales DESC;



SELECT
    Payment_Method,
    COUNT(DISTINCT Order_ID) AS Total_Orders,
    SUM(Sales_Amount) AS Total_Sales,
    SUM(Quantity) AS Units_Sold
FROM Nykaa
GROUP BY Payment_Method
ORDER BY Total_Orders DESC;



SELECT
    Order_Status,
    COUNT(DISTINCT Order_ID) AS Total_Orders,
    SUM(Sales_Amount) AS Total_Sales
FROM Nykaa
GROUP BY Order_Status
ORDER BY Total_Orders DESC;


SELECT
    Gender,
    COUNT(DISTINCT Customer_ID) AS Customers,
    COUNT(DISTINCT Order_ID) AS Orders,
    SUM(Sales_Amount) AS Total_Sales
FROM Nykaa
GROUP BY Gender
ORDER BY Total_Sales DESC;



SELECT
    Coupon_Used,
    COUNT(DISTINCT Order_ID) AS Total_Orders,
    SUM(Sales_Amount) AS Total_Sales,
    AVG(Discount_Percent) AS Average_Discount
FROM Nykaa
GROUP BY Coupon_Used
ORDER BY Total_Sales DESC;



SELECT
    Discount_Percent,
    COUNT(DISTINCT Order_ID) AS Total_Orders,
    SUM(Sales_Amount) AS Total_Sales,
    SUM(Quantity) AS Units_Sold
FROM Nykaa
GROUP BY Discount_Percent
ORDER BY Discount_Percent;



SELECT
    Customer_ID,
    COUNT(DISTINCT Order_ID) AS Total_Orders,
    SUM(Quantity) AS Total_Units,
    SUM(Sales_Amount) AS Total_Spend,
    AVG(Rating) AS Average_Rating
FROM Nykaa
GROUP BY Customer_ID
ORDER BY Total_Spend DESC;



SELECT TOP 10
    Customer_ID,
    COUNT(DISTINCT Order_ID) AS Total_Orders,
    SUM(Quantity) AS Total_Units,
    SUM(Sales_Amount) AS Total_Spend
FROM Nykaa
GROUP BY Customer_ID
ORDER BY Total_Spend DESC;


SELECT
    Customer_ID,
    COUNT(DISTINCT Order_ID) AS Total_Orders,
    SUM(Sales_Amount) AS Total_Spend,
    SUM(Sales_Amount)
        / COUNT(DISTINCT Order_ID) AS Customer_AOV
FROM Nykaa
GROUP BY Customer_ID
ORDER BY Customer_AOV DESC;



SELECT
    CASE
        WHEN Customer_Age BETWEEN 18 AND 24 THEN '18-24'
        WHEN Customer_Age BETWEEN 25 AND 34 THEN '25-34'
        WHEN Customer_Age BETWEEN 35 AND 44 THEN '35-44'
        WHEN Customer_Age BETWEEN 45 AND 54 THEN '45-54'
        ELSE '55+'
    END AS Age_Group,

    COUNT(DISTINCT Customer_ID) AS Customers,
    COUNT(DISTINCT Order_ID) AS Orders,
    SUM(Sales_Amount) AS Total_Sales

FROM Nykaa

GROUP BY
    CASE
        WHEN Customer_Age BETWEEN 18 AND 24 THEN '18-24'
        WHEN Customer_Age BETWEEN 25 AND 34 THEN '25-34'
        WHEN Customer_Age BETWEEN 35 AND 44 THEN '35-44'
        WHEN Customer_Age BETWEEN 45 AND 54 THEN '45-54'
        ELSE '55+'
    END

ORDER BY Total_Sales DESC;


SELECT
    AVG(Delivery_Days) AS Average_Delivery_Days,
    MIN(Delivery_Days) AS Minimum_Delivery_Days,
    MAX(Delivery_Days) AS Maximum_Delivery_Days
FROM Nykaa
WHERE Order_Status <> 'Cancelled';


SELECT
    Category,
    Brand,
    SUM(Sales_Amount) AS Total_Sales,
    SUM(Quantity) AS Units_Sold
FROM Nykaa
GROUP BY
    Category,
    Brand
ORDER BY
    Category,
    Total_Sales DESC;



SELECT
    Product_ID,
    Product_Name,
    AVG(Rating) AS Average_Rating,
    SUM(Sales_Amount) AS Total_Sales,
    SUM(Quantity) AS Units_Sold
FROM Nykaa
GROUP BY
    Product_ID,
    Product_Name
HAVING AVG(Rating) >= 4.5
ORDER BY
    Average_Rating DESC,
    Total_Sales DESC;