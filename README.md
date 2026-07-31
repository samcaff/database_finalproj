
# Database Final Project

## Data requirements:

Customer

-	Customer_ID 
-	Name

Product

-	Product_ID 
-	Name
-	Price
-	Stock

Staff

-	Staff_ID 
-	Name
-	Role
Purchases

-	Purchase_ID 
-	Total_Price
-	Purchase_Date
-	Quantity

Product_Categories

-	Category_ID 
-	Name

## Use cases:

Staff members: Utilizes the database to manage inventories, view past transactions and customer history for research purposes, identify product information and add/edit products within the database

Customers: Uses the database as a means of browsing available products to purchase, view their past purchases, and make new purchases.
 
## ER Diagram:
 <img width="975" height="908" alt="image" src="https://github.com/user-attachments/assets/b6a174b1-4fc2-494b-9748-32049deeb193" />


 
## Schema Design:

Customer (Customer_ID (PK), Name)

Purchase (Purchase_ID (PK), Customer_ID (FK), Product_ID (FK), Purchase_Date, Total_Price, Quantity)

Product (Product_ID (PK), Category_ID (FK), Name, Price, Stock)

Product_Category (Category_ID (PK), Name)

Staff (Staff_ID (PK), Category_ID (FK), Name, Role)




