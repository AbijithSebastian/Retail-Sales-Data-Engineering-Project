#!/usr/bin/env python
# coding: utf-8

# # Retail Sales Data Processing and Business Insights Generation
# 
# ## NeoStats Data Engineering Assignment
# 
# ### Objective
# Build an end-to-end retail data engineering pipeline including:
# - Data ingestion
# - Data cleaning
# - Data transformation
# - PII masking
# - Validation checks
# - KPI generation
# - Power BI reporting
# 
# ### Technologies Used
# - Python
# - Pandas
# - Jupyter Notebook
# - Power BI
# - GitHub

# In[1]:


import pandas as pd
import numpy as np


# In[2]:


file_path = "../Dataset/USECASE - Data Engineering.xlsx"
excel_file = pd.ExcelFile(file_path)
excel_file.sheet_names


# In[3]:


product_details = pd.read_excel(file_path, sheet_name="product_details")
retail_data1 = pd.read_excel(file_path, sheet_name="retail_data1")
retail_data2 = pd.read_excel(file_path, sheet_name="retail_data2")


# In[4]:


print("Product Details Shape:", product_details.shape)
print("Retail Data1 Shape:", retail_data1.shape)
print("Retail Data2 Shape:", retail_data2.shape)


# In[7]:


print("Product Details Columns:\n",product_details.columns)

print("\nRetail Data1 Columns:\n",retail_data1.columns)

print("\nRetail Data2 Columns:\n",retail_data2.columns)


# In[12]:


product_details.head(10)


# In[13]:


retail_data1.head(10)


# In[14]:


retail_data2.head(10)


# In[15]:


product_details.info()


# In[16]:


retail_data1.info()


# In[17]:


retail_data2.info()


# In[18]:


product_details.isnull().sum()


# In[19]:


retail_data1.isnull().sum()


# In[20]:


retail_data2.isnull().sum()


# In[21]:


print("Retail Data1 Duplicates:", retail_data1.duplicated().sum())
print("Retail Data2 Duplicates:", retail_data2.duplicated().sum())


# In[22]:


print(retail_data1["category"].unique())


# In[23]:


print(retail_data2["category"].unique())


# In[24]:


print(retail_data1["product_name"].unique())


# In[25]:


print(retail_data2["product_name"].unique())


# In[26]:


retail_data1[retail_data1["quantity"] <= 0]


# In[27]:


retail_data2[retail_data2["quantity"] <= 0]


# In[28]:


retail_data1["transaction_date"].head(20)


# In[29]:


retail_data2["transaction_date"].head(20)


# In[30]:


retail_data1["discount"].describe()


# In[31]:


retail_data2["discount"].describe()


# In[32]:


print(retail_data1["payment_method"].unique())


# In[33]:


print(retail_data2["payment_method"].unique())


# In[34]:


print("Product ID Unique:",
      product_details["product_id"].is_unique)

print("Retail1 Transaction ID Unique:",
      retail_data1["transaction_id"].is_unique)

print("Retail2 Transaction ID Unique:",
      retail_data2["transaction_id"].is_unique)


# In[35]:


retail_data1[
    retail_data1["transaction_id"].duplicated(keep=False)
].sort_values("transaction_id")


# In[36]:


retail_data2[
    retail_data2["transaction_id"].duplicated(keep=False)
].sort_values("transaction_id")


# In[37]:


retail_data1.describe()


# In[38]:


retail_data2.describe()


# In[39]:


retail1_clean = retail_data1.copy()

retail2_clean = retail_data2.copy()


# In[43]:


category_mapping = {
    "ELEC": "Electronics",
    "electronics": "Electronics",
    "Electronics": "Electronics",

    "FURN": "Furniture",
    "furniture": "Furniture",
    "Furniture": "Furniture",

    "HOME": "Home Appliances",
    "home appliances": "Home Appliances",
    "Home Appliances": "Home Appliances",

    "CLOTH": "Clothing",
    "clothing": "Clothing",
    "Clothing": "Clothing"
}


# In[44]:


retail1_clean["category"] = (
    retail1_clean["category"]
    .str.strip()
    .map(category_mapping)
)

retail2_clean["category"] = (
    retail2_clean["category"]
    .str.strip()
    .map(category_mapping)
)


# In[45]:


print(retail1_clean["category"].unique())


# In[46]:


print(retail2_clean["category"].unique())


# In[47]:


retail1_clean["product_name"] = (
    retail1_clean["product_name"]
    .str.strip()
    .str.title()
)

retail2_clean["product_name"] = (
    retail2_clean["product_name"]
    .str.strip()
    .str.title()
)


# In[48]:


print(sorted(retail1_clean["product_name"].unique()))


# In[49]:


print(sorted(retail2_clean["product_name"].unique()))


# In[50]:


product_mapping = {
    "Laptop": "Laptop",
    "Phone": "Phone",
    "Tv": "TV",
    "Refrigerator": "Refrigerator",
    "Shoes": "Shoes",
    "Sofa": "Sofa",
    "Dining Table": "Dining Table",
    "Mixer Grinder": "Mixer Grinder",
    "Microwave": "Microwave",
    "Shirt": "Shirt"
}


# In[51]:


retail1_clean["product_name"] = (
    retail1_clean["product_name"]
    .map(product_mapping)
)

retail2_clean["product_name"] = (
    retail2_clean["product_name"]
    .map(product_mapping)
)


# In[52]:


print(sorted(retail1_clean["product_name"].unique()))


# In[53]:


print(sorted(retail2_clean["product_name"].unique()))


# In[54]:


retail1_clean["transaction_date"] = pd.to_datetime(
    retail1_clean["transaction_date"],
    errors="coerce"
)

retail2_clean["transaction_date"] = pd.to_datetime(
    retail2_clean["transaction_date"],
    errors="coerce"
)


# In[55]:


retail1_clean["transaction_date"].dtype


# In[56]:


retail2_clean["transaction_date"].dtype


# In[57]:


retail1_clean["transaction_date"].isnull().sum()


# In[58]:


retail2_clean["transaction_date"].isnull().sum()


# In[65]:


price_mapping = (
    product_details
    .set_index("product_id")["price"]
    .to_dict()
)


# In[66]:


retail1_clean["price"] = retail1_clean["price"].fillna(
    retail1_clean["product_id"].map(price_mapping)
)

retail2_clean["price"] = retail2_clean["price"].fillna(
    retail2_clean["product_id"].map(price_mapping)
)


# In[67]:


print(retail1_clean["price"].isnull().sum())


# In[68]:


print(retail2_clean["price"].isnull().sum())


# In[69]:


retail1_clean = retail1_clean[
    retail1_clean["quantity"] > 0
]

retail2_clean = retail2_clean[
    retail2_clean["quantity"] > 0
]


# In[70]:


retail1_clean = retail1_clean[
    retail1_clean["payment_status"] == "successful"
]

retail2_clean = retail2_clean[
    retail2_clean["payment_status"] == "successful"
]


# In[74]:


print(retail1_clean.shape)

print(retail2_clean.shape)


# In[75]:


print(
    retail1_clean[retail1_clean["quantity"] <= 0].shape
)

print(
    retail2_clean[retail2_clean["quantity"] <= 0].shape
)


# In[76]:


print(
    retail1_clean["transaction_id"]
    .duplicated()
    .sum()
)

print(
    retail2_clean["transaction_id"]
    .duplicated()
    .sum()
)


# In[77]:


retail1_clean["masked_email"] = (
    retail1_clean["email"]
    .str[0]
    + "*******@"
    + retail1_clean["email"].str.split("@").str[1]
)

retail2_clean["masked_email"] = (
    retail2_clean["email"]
    .str[0]
    + "*******@"
    + retail2_clean["email"].str.split("@").str[1]
)


# In[78]:


retail1_clean["phone"] = (
    retail1_clean["phone"]
    .astype(str)
)

retail2_clean["phone"] = (
    retail2_clean["phone"]
    .astype(str)
)


# In[79]:


retail1_clean["masked_phone"] = (
    "******"
    + retail1_clean["phone"].str[-4:]
)

retail2_clean["masked_phone"] = (
    "******"
    + retail2_clean["phone"].str[-4:]
)


# In[80]:


retail1_clean[
    ["email", "masked_email", "phone", "masked_phone"]
].head()


# In[81]:


retail2_clean[
    ["email", "masked_email", "phone", "masked_phone"]
].head()


# In[82]:


retail1_clean = retail1_clean.drop(
    columns=["email", "phone"]
)

retail2_clean = retail2_clean.drop(
    columns=["email", "phone"]
)


# In[83]:


print(retail1_clean.columns)


# In[84]:


print(retail2_clean.columns)


# In[85]:


print(retail1_clean.isnull().sum())


# In[86]:


print(retail2_clean.isnull().sum())


# In[87]:


final_retail_data = pd.concat(
    [retail1_clean, retail2_clean],
    ignore_index=True
)


# In[88]:


print(final_retail_data.shape)


# In[89]:


final_retail_data.head()


# In[90]:


final_retail_data["gross_revenue"] = (
    final_retail_data["price"]
    * final_retail_data["quantity"]
)


# In[91]:


final_retail_data["discount_amount"] = (
    final_retail_data["gross_revenue"]
    * final_retail_data["discount"]
)


# In[92]:


final_retail_data["final_revenue"] = (
    final_retail_data["gross_revenue"]
    - final_retail_data["discount_amount"]
)


# In[93]:


final_retail_data[
    [
        "price",
        "quantity",
        "discount",
        "gross_revenue",
        "discount_amount",
        "final_revenue"
    ]
].head()


# In[94]:


total_revenue = final_retail_data["final_revenue"].sum()

print("Total Revenue:", total_revenue)


# In[95]:


revenue_by_category = (
    final_retail_data
    .groupby("category")["final_revenue"]
    .sum()
    .sort_values(ascending=False)
)

print(revenue_by_category)


# In[96]:


revenue_by_city = (
    final_retail_data
    .groupby("city")["final_revenue"]
    .sum()
    .sort_values(ascending=False)
)

print(revenue_by_city)


# In[97]:


best_selling_products = (
    final_retail_data
    .groupby("product_name")["final_revenue"]
    .sum()
    .sort_values(ascending=False)
)

print(best_selling_products)


# In[98]:


final_retail_data["month"] = (
    final_retail_data["transaction_date"]
    .dt.month_name()
)


# In[99]:


monthly_revenue = (
    final_retail_data
    .groupby("month")["final_revenue"]
    .sum()
    .sort_values(ascending=False)
)

print(monthly_revenue)


# In[100]:


payment_analysis = (
    final_retail_data
    .groupby("payment_method")["final_revenue"]
    .sum()
    .sort_values(ascending=False)
)

print(payment_analysis)


# In[101]:


total_transactions = (
    final_retail_data["transaction_id"]
    .nunique()
)

print("Total Transactions:", total_transactions)


# In[102]:


output_path = "../Output/final_retail_curated_dataset.csv"

final_retail_data.to_csv(
    output_path,
    index=False
)

print("Final curated dataset exported successfully.")


# In[103]:


print("Final Dataset Shape:")

print(final_retail_data.shape)


# In[104]:


final_retail_data.isnull().sum()


# In[105]:


duplicate_transactions = (
    final_retail_data["transaction_id"]
    .duplicated()
    .sum()
)

print(
    "Duplicate Transaction IDs:",
    duplicate_transactions
)


# In[106]:


validation_check = (
    final_retail_data["gross_revenue"]
    - final_retail_data["discount_amount"]
)

comparison = (
    validation_check
    == final_retail_data["final_revenue"]
)

print(
    "Revenue Validation Passed:",
    comparison.all()
)


# In[107]:


invalid_quantity_count = (
    final_retail_data[
        final_retail_data["quantity"] <= 0
    ].shape[0]
)

print(
    "Invalid Quantity Records:",
    invalid_quantity_count
)


# In[108]:


print(
    final_retail_data["payment_status"]
    .unique()
)


# In[109]:


average_transaction_value = (
    final_retail_data["final_revenue"].sum()
    / final_retail_data["transaction_id"].nunique()
)

print(
    "Average Transaction Value:",
    round(average_transaction_value, 2)
)


# In[110]:


top_5_cities = (
    final_retail_data
    .groupby("city")["final_revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(5)
)

print(top_5_cities)


# In[111]:


top_customers = (
    final_retail_data
    .groupby("customer_name")["final_revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(5)
)

print(top_customers)


# In[112]:


average_discount_by_category = (
    final_retail_data
    .groupby("category")["discount"]
    .mean()
    .sort_values(ascending=False)
)

print(average_discount_by_category)


# In[113]:


quantity_by_product = (
    final_retail_data
    .groupby("product_name")["quantity"]
    .sum()
    .sort_values(ascending=False)
)

print(quantity_by_product)


# In[114]:


category_contribution = (
    revenue_by_category
    / total_revenue
) * 100

print(category_contribution.round(2))


# In[115]:


final_retail_data["year"] = (
    final_retail_data["transaction_date"]
    .dt.year
)


# In[116]:


final_retail_data["month_number"] = (
    final_retail_data["transaction_date"]
    .dt.month
)


# In[117]:


print("========== FINAL BUSINESS SUMMARY ==========")

print(f"Total Revenue: {round(total_revenue, 2)}")

print(f"Total Transactions: {total_transactions}")

print(f"Top Revenue Category: {revenue_by_category.index[0]}")

print(f"Top Revenue City: {revenue_by_city.index[0]}")

print(f"Best Selling Product: {best_selling_products.index[0]}")

print(f"Highest Revenue Month: {monthly_revenue.index[0]}")


# In[ ]:




