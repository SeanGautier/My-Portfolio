# Banking Data Warehouse

Course project. Design of a data warehouse for a banking domain, focused on customer metrics and churn risk.

![Source systems from the data dictionary](images/source_systems.png)
*Source systems from the data dictionary*

![Fact table field mapping from the data dictionary](images/fact_table_mapping.png)
*Fact table field mapping from the data dictionary*

**What I did**
- Mapped source systems (core banking, CRM, branch operations, fee management) to warehouse tables.
- Designed a star schema with dimension tables (such as `Dim_Date`) and a `Fact_CustomerMetrics` fact table, with a data dictionary and field mappings.
- Wrote the extract, transform and load steps, including data cleaning rules and a derived `ChurnRiskScore`.
- Built the data model in Microsoft Access.

**Tools:** Microsoft Access, Excel, Word

**Open first:** `Gautier_data_warehouse project_workbook_2025a.docx`.

| File | What it is |
|---|---|
| `Gautier_data_warehouse project_workbook_2025a.docx` | Project workbook: domain, ETL steps |
| `Gautier_Data_Dictionary.xlsx` | Source systems, warehouse tables, field mapping and transformations |
| `Banking_DW.accdb` | Access database with the data model |
